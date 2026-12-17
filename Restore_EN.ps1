# Restore_EN.ps1 - 还原 KinitoPET 英文原版
# 用法: 以管理员身份运行 PowerShell, 执行 .\Restore_EN.ps1
param(
    [string]$GameDir = 'D:\Games\KinitoPET\KinitoPET'
)

$ErrorActionPreference = 'Stop'

$bak = Join-Path $GameDir 'KinitoPET.pck.bak'
$pck = Join-Path $GameDir 'KinitoPET.pck'
if (Test-Path $bak) {
    Copy-Item $bak $pck -Force
    Write-Host "已还原 KinitoPET.pck"
} else {
    Write-Warning "未找到备份 $bak, 跳过 pck 还原"
}

foreach ($f in @('msg1.vbs', 'msg2.vbs')) {
    $bakf = Join-Path $GameDir "extra\$f.bak"
    if (Test-Path $bakf) {
        Copy-Item $bakf (Join-Path $GameDir "extra\$f") -Force
        Remove-Item $bakf
        Write-Host "已还原 extra\$f"
    }
}

Write-Host '还原完成.'
