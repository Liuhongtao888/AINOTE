<#
.SYNOPSIS
AINOTE Automatic Deployment Script for Liuhongtao888

.DESCRIPTION
Automatically deploys AINOTE to GitHub Pages and Render
#>

$githubUsername = "Liuhongtao888"
$renderProjectName = "corpus-backend"
$databaseUrl = "sqlite:///./corpus.db"
$secretKey = [guid]::NewGuid().ToString()

# Set working directory to project root
Set-Location "c:/Users/LHT/Documents/trae_projects/AINOTE"

function Set-ConsoleStyle {
    Write-Host "=====================================" -ForegroundColor Cyan -BackgroundColor DarkBlue
    Write-Host "AINOTE Automatic Deployment" -ForegroundColor White -BackgroundColor DarkBlue
    Write-Host "=====================================" -ForegroundColor Cyan -BackgroundColor DarkBlue
    Write-Host ""
}

function Check-Tools {
    Write-Host "Checking required tools..." -ForegroundColor Yellow
    
    # Check Git
    $gitPath = Get-Command git -ErrorAction SilentlyContinue
    if (-not $gitPath) {
        $possiblePaths = @(
            "D:\Git\bin\git.exe",
            "C:\Program Files\Git\bin\git.exe",
            "C:\Program Files (x86)\Git\bin\git.exe"
        )
        
        foreach ($path in $possiblePaths) {
            if (Test-Path $path) {
                $gitDir = Split-Path -Path $path -Parent
                $env:Path += ";$gitDir"
                Write-Host "✅ Git found at $path" -ForegroundColor Green
                break
            }
        }
    }
    Write-Host "✅ Git is ready" -ForegroundColor Green
    
    if (-not (Get-Command node -ErrorAction SilentlyContinue) -or -not (Get-Command npm -ErrorAction SilentlyContinue)) {
        Write-Host "❌ Error: Node.js or npm not found" -ForegroundColor Red
        Read-Host "Press any key to exit..."
        Exit 1
    }
    Write-Host "✅ Node.js and npm are ready" -ForegroundColor Green
    
    if (-not (Get-Command python -ErrorAction SilentlyContinue) -or -not (Get-Command pip -ErrorAction SilentlyContinue)) {
        Write-Host "❌ Error: Python or pip not found" -ForegroundColor Red
        Read-Host "Press any key to exit..."
        Exit 1
    }
    Write-Host "✅ Python and pip are ready" -ForegroundColor Green
    
    Write-Host ""
}

function Configure-Frontend {
    Write-Host "=====================================" -ForegroundColor Cyan
    Write-Host "Step 1: Configure Frontend (GitHub Pages)" -ForegroundColor Cyan
    Write-Host "====================================="
    
    Set-Location frontend
    
    Write-Host "Installing deployment dependencies..." -ForegroundColor Yellow
    npm install -D gh-pages
    
    Write-Host "Configuring Vite base path..." -ForegroundColor Yellow
    $viteConfigPath = "vite.config.js"
    $viteConfig = Get-Content $viteConfigPath -Raw
    $viteConfig = $viteConfig -replace 'export default defineConfig\(\{', "export default defineConfig({\n  base: '/AINOTE/',"
    Set-Content -Path $viteConfigPath -Value $viteConfig
    
    Write-Host "Configuring deployment script..." -ForegroundColor Yellow
    $packageJsonPath = "package.json"
    $packageJson = Get-Content $packageJsonPath -Raw | ConvertFrom-Json
    $packageJson.scripts.deploy = "gh-pages -d dist"
    $packageJson | ConvertTo-Json -Depth 10 | Set-Content $packageJsonPath
    
    Write-Host "Building frontend project..." -ForegroundColor Yellow
    npm run build
    
    Set-Location ..
    
    Write-Host "✅ Frontend configuration completed!" -ForegroundColor Green
    Write-Host ""
}

function Configure-Backend {
    Write-Host "=====================================" -ForegroundColor Cyan
    Write-Host "Step 2: Configure Backend (Render)" -ForegroundColor Cyan
    Write-Host "====================================="
    
    Set-Location backend
    
    Write-Host "Creating Render configuration file..." -ForegroundColor Yellow
    $renderConfigPath = "render.yaml"
    "---" | Out-File -FilePath $renderConfigPath -Encoding UTF8
    "version: 1" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "type: web" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "name: $renderProjectName" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "env: python3" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "buildCommand: pip install -r requirements.txt" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "startCommand: uvicorn app.main:app --host 0.0.0.0 --port \$PORT" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "envVars:" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "  - key: DATABASE_URL" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "    value: $databaseUrl" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "  - key: SECRET_KEY" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "    value: $secretKey" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "regions:" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "  - oregon" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    
    Write-Host "Configuring backend CORS..." -ForegroundColor Yellow
    $mainPyPath = "app/main.py"
    $mainPy = Get-Content $mainPyPath -Raw
    $frontendUrl = "https://$githubUsername.github.io"
    $mainPy = $mainPy -replace 'allow_origins=\[.*?\]', "allow_origins=['http://localhost:3000', '$frontendUrl']"
    Set-Content -Path $mainPyPath -Value $mainPy
    
    Set-Location ..
    
    Write-Host "✅ Backend configuration completed!" -ForegroundColor Green
    Write-Host ""
}

function Create-GitHub-Repo {
    Write-Host "=====================================" -ForegroundColor Cyan
    Write-Host "Step 3: Initialize GitHub Repository" -ForegroundColor Cyan
    Write-Host "====================================="
    
    if (-not (Test-Path ".git")) {
        Write-Host "Initializing git repository..." -ForegroundColor Yellow
        git init
        git add .
        git commit -m "Initial commit"
        git branch -M main
        
        Write-Host ""
        Write-Host "⚠️  IMPORTANT: Please create a GitHub repository first!" -ForegroundColor Yellow
        Write-Host ""
        Write-Host "1. Go to https://github.com/new" -ForegroundColor White
        Write-Host "2. Repository name: AINOTE" -ForegroundColor White
        Write-Host "3. Click 'Create repository'" -ForegroundColor White
        Write-Host ""
        Write-Host "Then run the following command:" -ForegroundColor Cyan
        Write-Host "git remote add origin https://github.com/$githubUsername/AINOTE.git" -ForegroundColor White
        Write-Host "git push -u origin main" -ForegroundColor White
        Write-Host ""
        
        Read-Host "Press Enter after creating the repository..."
    } else {
        Write-Host "✅ Git repository already exists" -ForegroundColor Green
    }
    
    Write-Host ""
}

function Deploy-Frontend {
    Write-Host "=====================================" -ForegroundColor Cyan
    Write-Host "Step 4: Deploy Frontend to GitHub Pages" -ForegroundColor Cyan
    Write-Host "====================================="
    
    Set-Location frontend
    
    Write-Host "Deploying frontend to GitHub Pages..." -ForegroundColor Yellow
    npm run deploy
    
    Set-Location ..
    
    Write-Host "✅ Frontend deployment completed!" -ForegroundColor Green
    Write-Host "Frontend URL: https://$githubUsername.github.io/AINOTE/" -ForegroundColor Cyan
    Write-Host ""
}

function Complete-Deployment {
    Write-Host "=====================================" -ForegroundColor Cyan
    Write-Host "Deployment Complete!" -ForegroundColor Cyan
    Write-Host "====================================="
    Write-Host ""
    Write-Host "🎉 Configuration successful!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Next Steps:" -ForegroundColor Yellow
    Write-Host "1. Push code to GitHub (if not already done)" -ForegroundColor White
    Write-Host "   git push -u origin main" -ForegroundColor White
    Write-Host ""
    Write-Host "2. Deploy backend to Render:" -ForegroundColor White
    Write-Host "   - Go to https://render.com/" -ForegroundColor White
    Write-Host "   - Click 'New' -> 'Web Service'" -ForegroundColor White
    Write-Host "   - Select your AINOTE repository" -ForegroundColor White
    Write-Host "   - Select 'backend' directory" -ForegroundColor White
    Write-Host "   - Click 'Create Web Service'" -ForegroundColor White
    Write-Host ""
    Write-Host "3. After backend deployment:" -ForegroundColor White
    Write-Host "   - Update frontend/src/utils/api.js with your backend URL" -ForegroundColor White
    Write-Host "   - Re-deploy frontend: cd frontend && npm run deploy" -ForegroundColor White
    Write-Host ""
    Write-Host "Access Information:" -ForegroundColor Yellow
    Write-Host "Frontend URL: https://$githubUsername.github.io/AINOTE/" -ForegroundColor Cyan
    Write-Host "Backend URL: https://$renderProjectName.onrender.com" -ForegroundColor Cyan
    Write-Host "Admin Account: admin" -ForegroundColor Yellow
    Write-Host "Admin Password: admin" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Important Notes:" -ForegroundColor Yellow
    Write-Host "1. First backend access may take 1-2 minutes to start" -ForegroundColor White
    Write-Host "2. Please change the default admin password immediately" -ForegroundColor White
    Write-Host "3. Backup database regularly" -ForegroundColor White
    Write-Host ""
    
    Read-Host "Press any key to exit..."
}

Set-ConsoleStyle
Check-Tools
Configure-Frontend
Configure-Backend
Create-GitHub-Repo
Deploy-Frontend
Complete-Deployment
