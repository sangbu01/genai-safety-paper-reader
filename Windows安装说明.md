# Windows 安装

用 PowerShell 进入含 `SKILL.md` 的目录，运行。

```powershell
python -m pip install -r scripts/requirements.txt
$dst = Join-Path $HOME '.agents\skills\genai-safety-paper-reader'
New-Item -ItemType Directory -Force -Path $dst | Out-Null
Copy-Item -LiteralPath 'SKILL.md','scripts','references','assets' -Destination $dst -Recurse -Force
```

在 Codex 选择技能，附上 PDF，输入 [调用提示词](常用提示词.md)。列表没更新时重启 Codex。
