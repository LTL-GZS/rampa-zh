# 跟随上游：拉取 lordon1a/rampa 的 main，合并进来，重建语言包骨架（已有译文保留），编译。
# 用法：powershell -ExecutionPolicy Bypass -File .\一键同步上游.ps1 [-Derle]
param([switch]$Derle)
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot

if (-not (git remote | Select-String '^upstream$')) {
    git remote add upstream https://github.com/lordon1a/rampa.git
}

Write-Host '拉取上游…'
git fetch upstream main --tags
if ($LASTEXITCODE -ne 0) { throw '拉取上游失败' }

Write-Host '合并上游…'
git merge --no-edit upstream/main
if ($LASTEXITCODE -ne 0) {
    throw '合并有冲突：请先手动解决（通常是 src/dil.rs 的 Dil 枚举、HEPSI 与 dil_makro/lib.rs 的 DILLER），再重新运行'
}

Write-Host '重建语言包骨架（1,435 条之外的差异会补进来，已有译文保留）…'
# cikar 会重写全部语言的 po；只留 zh_CN，其余回滚成上游原样
python araclar/ceviri.py cikar
git checkout -- dil/de dil/es dil/fr dil/it dil/pl dil/pt_BR dil/ru
if ($LASTEXITCODE -ne 0 -and -not (git status --porcelain dil | Select-String 'dil/')) { throw '语言包回滚失败' }

Write-Host '覆盖率：'
python araclar/ceviri.py denetle 2>&1 | Select-String 'zh_CN:'

if ($Derle) {
    Write-Host '编译…'
    cargo build --release --bin rampa
    if ($LASTEXITCODE -ne 0) { throw '编译失败' }
    Write-Host '完成：target\release\rampa.exe'
} else {
    Write-Host '骨架已更新。用 cargo build --release --bin rampa 编译，或加 -Derle 直接编译。'
}