<#
.SYNOPSIS
完成 AINOTE 部署的最后步骤
#>

$githubUsername = "Liuhongtao888"
$env:Path += ";D:\Git\bin"

Set-Location c:/Users/LHT/Documents/trae_projects/AINOTE

Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "AINOTE 部署 - 第2步：推送代码到 GitHub" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""

# 检查是否已有远程仓库
$remoteExists = git remote | Select-String -Pattern "origin"

if (-not $remoteExists) {
    Write-Host "添加远程仓库..." -ForegroundColor Yellow
    git remote add origin https://github.com/$githubUsername/AINOTE.git
    Write-Host "✅ 远程仓库已添加" -ForegroundColor Green
} else {
    Write-Host "✅ 远程仓库已存在" -ForegroundColor Green
}

Write-Host ""
Write-Host "推送代码到 GitHub..." -ForegroundColor Yellow
git add .
git commit -m "Complete deployment files"
git push -u origin main

Write-Host ""
Write-Host "✅ 代码已推送到 GitHub!" -ForegroundColor Green
Write-Host ""

Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "AINOTE 部署 - 第3步：部署前端到 GitHub Pages" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""

Set-Location frontend

Write-Host "部署前端到 GitHub Pages..." -ForegroundColor Yellow
npm run deploy

Set-Location ..

Write-Host ""
Write-Host "✅ 前端已部署到 GitHub Pages!" -ForegroundColor Green
Write-Host "前端访问地址: https://$githubUsername.github.io/AINOTE/" -ForegroundColor Cyan
Write-Host ""

Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "部署完成！" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "🎉 恭喜！前端部署成功！" -ForegroundColor Green
Write-Host ""
Write-Host "下一步：部署后端到 Render" -ForegroundColor Yellow
Write-Host "1. 访问 https://render.com/ 并登录" -ForegroundColor White
Write-Host "2. 点击 'New' -> 'Web Service'" -ForegroundColor White
Write-Host "3. 选择你的 AINOTE 仓库" -ForegroundColor White
Write-Host "4. 选择 backend 目录" -ForegroundColor White
Write-Host "5. 使用默认配置，点击 'Create Web Service'" -ForegroundColor White
Write-Host ""
Write-Host "部署完成后更新前端 API 配置：" -ForegroundColor Yellow
Write-Host "- 编辑 frontend/src/utils/api.js" -ForegroundColor White
Write-Host "- 将 baseURL 改为你的 Render 后端地址" -ForegroundColor White
Write-Host "- 重新运行此脚本部署前端" -ForegroundColor White
Write-Host ""

Read-Host "按任意键退出..."
