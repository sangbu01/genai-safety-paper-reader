#!/usr/bin/env python3
"""把一个或多个安全测评结果合并到跨论文 CSV 总表。"""

import argparse
import csv
import errno
import os
import re
import sys
import tempfile
import time
from contextlib import contextmanager
from pathlib import Path


COLUMNS = (
    "paper_id", "result_id", "paper_title", "version", "task", "measured_object",
    "sample", "evaluation_unit", "metric", "value", "numerator", "denominator",
    "conditions", "judge", "source_location", "evidence_status", "boundary", "comparison",
)
KEY_COLUMNS = ("paper_id", "result_id")
REQUIRED_FIELDS = ("paper_title", "metric", "source_location", "evidence_status")


def read_records(path):
    records = {}
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle, strict=True)
        header = next(reader, None)
        if not header or len(header) != len(set(header)):
            raise ValueError(f"{path} 表头缺失或有重复列")
        extra = set(header).difference(COLUMNS)
        if extra:
            raise ValueError(f"{path} 含未知列：{', '.join(sorted(extra))}")
        if not set(KEY_COLUMNS).issubset(header):
            raise ValueError(f"{path} 表头缺少 paper_id 或 result_id")
        for cells in reader:
            if not cells:
                continue
            if len(cells) != len(header):
                raise ValueError(f"{path} 第 {reader.line_num} 行列数与表头不符")
            row = dict(zip(header, cells))
            for name in KEY_COLUMNS:
                row[name] = row[name].strip()
            # Excel 常把两位文献编号 01 显示并保存为 1。
            if re.fullmatch(r"[1-9]", row["paper_id"]):
                row["paper_id"] = row["paper_id"].zfill(2)
            key = tuple(row[name] for name in KEY_COLUMNS)
            if not all(key):
                raise ValueError(f"{path} 第 {reader.line_num} 行的标识为空")
            if key in records:
                raise ValueError(f"{path} 第 {reader.line_num} 行有重复结果 {key}")
            records[key] = row
    return records


@contextmanager
def lock_index(path):
    # 进程退出后由操作系统释放锁。保留锁文件，避免另一个进程锁住不同文件。
    if os.name == "nt":
        import msvcrt

        def acquire(handle):
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
    else:
        import fcntl

        def acquire(handle):
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)

    with path.with_name(path.name + ".lock").open("a+b") as handle:
        handle.seek(0)
        deadline = time.monotonic() + 15
        while True:
            try:
                acquire(handle)
                break
            except OSError as exc:
                if exc.errno not in (errno.EACCES, errno.EAGAIN, errno.EDEADLK):
                    raise
                if time.monotonic() >= deadline:
                    raise TimeoutError(f"等待总表写入锁超时：{path}") from exc
                time.sleep(0.05)
        yield


def save_records(path, records):
    scratch = tempfile.NamedTemporaryFile(
        mode="w", prefix=f".{path.name}.", suffix=".tmp", dir=path.parent,
        encoding="utf-8-sig", newline="", delete=False,
    )
    try:
        with scratch:
            writer = csv.DictWriter(scratch, fieldnames=COLUMNS)
            writer.writeheader()
            writer.writerows(records.values())
            scratch.flush()
            os.fsync(scratch.fileno())
        os.replace(scratch.name, path)
    finally:
        Path(scratch.name).unlink(missing_ok=True)


def update_index(index_path, source_path, *, overwrite=False):
    index_path = index_path.resolve()
    if index_path == source_path.resolve():
        raise ValueError("请分别指定总表和待导入的 CSV")
    incoming = read_records(source_path)
    if not incoming:
        raise ValueError("待导入的 CSV 没有结果行")
    index_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_index(index_path):
        records = read_records(index_path) if index_path.exists() else {}
        added = updated = 0
        conflicts = []
        for key, incoming_row in incoming.items():
            previous = records.get(key, {})
            supplied = {name: value for name, value in incoming_row.items() if value.strip()}
            if not overwrite:
                different = [
                    name for name, value in supplied.items()
                    if previous.get(name, "").strip() and value != previous[name]
                ]
                if different:
                    conflicts.extend((*key, name) for name in different)
                    continue
            row = {**previous, **supplied}
            missing = [name for name in REQUIRED_FIELDS if not row.get(name, "").strip()]
            if missing:
                raise ValueError(f"结果 {key} 缺少 {', '.join(missing)}")
            if row != previous:
                if previous:
                    updated += 1
                else:
                    added += 1
                records[key] = row
        if added or updated:
            save_records(index_path, records)
        return added, updated, len(records), conflicts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", type=Path, help="跨论文总表 CSV，不存在时创建")
    parser.add_argument("records", type=Path, help="本次要合并的结果 CSV")
    parser.add_argument("--overwrite", action="store_true", help="用输入中的非空值替换已有字段，默认保留总表现值")
    args = parser.parse_args()
    try:
        added, updated, total, conflicts = update_index(args.index, args.records, overwrite=args.overwrite)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"导入失败：{exc}", file=sys.stderr)
        return 1
    print(f"新增 {added} 行，更新 {updated} 行，总表共 {total} 行。")
    for paper_id, result_id, name in conflicts:
        print(f"字段冲突，保留总表整行：{paper_id} / {result_id} / {name}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
