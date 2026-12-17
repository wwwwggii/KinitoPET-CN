# Install_CN.ps1 - 安装 KinitoPET 简体中文汉化补丁
# 用法: 以管理员身份运行 PowerShell, 执行 .\Install_CN.ps1
param(
    [string]$GameDir = 'D:\Games\KinitoPET\KinitoPET'
)

$ErrorActionPreference = 'Stop'
$Src = Split-Path -Parent $MyInvocation.MyCommand.Path

if (-not (Test-Path (Join-Path $GameDir 'KinitoPET.exe'))) {
    Write-Error "未在 $GameDir 找到 KinitoPET.exe, 请用 -GameDir 指定正确的游戏目录"
}

$bak = Join-Path $GameDir 'KinitoPET.pck.bak'
$pck = Join-Path $GameDir 'KinitoPET.pck'
if (-not (Test-Path $bak)) {
    Copy-Item $pck $bak
    Write-Host "已备份原版: $bak"
} else {
    Write-Host "原版备份已存在: $bak"
}

Copy-Item (Join-Path $Src 'KinitoPET.cn.pck') $pck -Force
Write-Host "已写入汉化版 KinitoPET.pck"

foreach ($f in @('msg1.vbs', 'msg2.vbs')) {
    $dst = Join-Path $GameDir "extra\$f"
    $bakf = "$dst.bak"
    if ((Test-Path $dst) -and -not (Test-Path $bakf)) { Copy-Item $dst $bakf }
    Copy-Item (Join-Path $Src "extra\$f") $dst -Force
    Write-Host "已写入 extra\$f"
}

Write-Host ''
Write-Host '安装完成. 启动游戏即可看到简体中文界面与字幕.'
Write-Host '如需还原英文原版, 运行 Restore_EN.ps1'
