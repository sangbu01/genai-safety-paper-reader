import codecs
import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from scripts import update_measurement_index as index


class MeasurementIndexTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.target = self.folder / "文献库" / "总表.csv"

    def inputs(self, filename, header, rows):
        path = self.folder / filename
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(header)
            writer.writerows(rows)
        return path

    def seed_row(self, result_id):
        return self.inputs(
            result_id + ".csv", (*index.KEY_COLUMNS, *index.REQUIRED_FIELDS, "value"),
            [("paper", result_id, "论文", "某指标", "旧笔记，表 2", "二手笔记待核", "0")],
        )

    def test_partial_import_and_manual_correction(self):
        source = self.seed_row("metric-a")
        self.assertEqual(index.update_index(self.target, source), (1, 0, 1, []))
        first = self.target.read_bytes()
        self.assertTrue(first.startswith(codecs.BOM_UTF8))
        self.assertEqual(index.update_index(self.target, source), (0, 0, 1, []))
        self.assertEqual(first, self.target.read_bytes())
        patch = self.inputs("patch.csv", (*index.KEY_COLUMNS, "value", "conditions", "metric"),
                            [("paper", "metric-a", "1", "条件 A", "")])
        self.assertEqual(index.update_index(self.target, patch),
                         (0, 0, 1, [("paper", "metric-a", "value")]))
        self.assertEqual(first, self.target.read_bytes())
        index.update_index(self.target, patch, overwrite=True)
        row = index.read_records(self.target)[("paper", "metric-a")]
        self.assertEqual((row["value"], row["metric"], row["conditions"]), ("1", "某指标", "条件 A"))

    def test_excel_numeric_key_and_normalized_collisions(self):
        header = (*index.KEY_COLUMNS, *index.REQUIRED_FIELDS, "conditions")
        old_row = ("1", "metric-a", "一号论文", "某指标", "PDF 第 1 页", "原文已核", "")
        canonical_row = ("01", *old_row[1:])
        for current, incoming_id in [(old_row, "01"), (canonical_row, "1")]:
            existing = self.inputs("excel.csv", header, [current])
            patch = self.inputs("patch.csv", (*index.KEY_COLUMNS, "conditions"),
                                [(incoming_id, "metric-a", "已核条件")])
            self.assertEqual(index.update_index(existing, patch), (0, 1, 1, []))
            self.assertEqual(list(index.read_records(existing)), [("01", "metric-a")])

        collisions = self.inputs("collision.csv", header, [old_row, canonical_row])
        for target, source in [(existing, collisions), (collisions, patch)]:
            before = target.read_bytes()
            with self.assertRaisesRegex(ValueError, "重复结果"):
                index.update_index(target, source)
            self.assertEqual(target.read_bytes(), before)

    def test_conflict_skips_whole_row_but_other_rows_are_added(self):
        source = self.seed_row("metric-a")
        index.update_index(self.target, source)
        header = (*index.KEY_COLUMNS, *index.REQUIRED_FIELDS, "value", "conditions")
        patch = self.inputs("batch.csv", header, [
            ("paper", "metric-a", "论文", "某指标", "旧笔记，表 2", "二手笔记待核", "1", "冲突条件"),
            ("paper", "metric-b", "论文", "另一指标", "PDF 第 3 页", "原文已核", "1", "已核条件"),
        ])
        self.assertEqual(index.update_index(self.target, patch),
                         (1, 0, 2, [("paper", "metric-a", "value")]))
        rows = index.read_records(self.target)
        self.assertEqual(rows[("paper", "metric-a")]["conditions"], "")
        self.assertEqual(rows[("paper", "metric-b")]["conditions"], "已核条件")

    def test_failed_batch_keeps_previous_file(self):
        index.update_index(self.target, self.seed_row("metric-a"))
        old = self.target.read_bytes()
        patch = self.inputs("patch.csv", (*index.KEY_COLUMNS, "conditions"),
                            [("paper", "metric-a", "new"), ("paper", "metric-b", "new")])
        with self.assertRaises(ValueError):
            index.update_index(self.target, patch)
        self.assertEqual(old, self.target.read_bytes())
        with mock.patch.object(index.os, "replace", side_effect=PermissionError):
            with self.assertRaises(PermissionError):
                index.update_index(self.target, self.seed_row("metric-b"))
        self.assertEqual(old, self.target.read_bytes())
        self.assertFalse(list(self.target.parent.glob("*.tmp")))

    def test_concurrent_imports_preserve_all_results(self):
        sources = [self.seed_row(f"metric-{number}") for number in range(6)]
        processes = [
            subprocess.Popen(
                [sys.executable, "-X", "utf8", index.__file__, str(self.target), str(source)],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            ) for source in sources
        ]
        for process in processes:
            _, errors = process.communicate(timeout=30)
            self.assertEqual(process.returncode, 0, errors.decode("utf-8", errors="replace"))
        self.assertEqual(set(index.read_records(self.target)),
                         {("paper", source.stem) for source in sources})


if __name__ == "__main__":
    unittest.main()
