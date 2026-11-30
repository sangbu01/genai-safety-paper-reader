# Windows 安装

用 PowerShell 进入含 `SKILL.md` 的目录，运行。

```powershell
python -m pip install -r scripts/requirements.txt
$dst = Join-Path $HOME '.agents\skills\genai-safety-paper-reader'
New-Item -ItemType Directory -Force -Path $dst | Out-Null
Copy-Item -LiteralPath 'SKILL.md','scripts','references','assets' -Destination $dst -Recurse -Force
```

在 Codex 选择技能，附上 PDF，输入 [调用提示词](常用提示词.md)。列表没更新时重启 Codex。

已在源目录绑定个人文献库时，只需将该配置复制到安装目录。配置中的路径指向同一份文献数据。

```powershell
if (Test-Path -LiteralPath '_local/library.json') {
    $personalSettings = Join-Path $dst '_local'
    New-Item -ItemType Directory -Force -Path $personalSettings | Out-Null
    Copy-Item -LiteralPath '_local/library.json' -Destination $personalSettings -Force
}
```
