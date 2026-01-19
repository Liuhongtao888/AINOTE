<#
.SYNOPSIS
AINOTE One-Click Deployment Script

.DESCRIPTION
Automatically configures and deploys frontend to GitHub Pages and backend to Render
#>

function Set-ConsoleStyle {
    Write-Host "=====================================" -ForegroundColor Cyan -BackgroundColor DarkBlue
    Write-Host "AINOTE One-Click Deployment" -ForegroundColor White -BackgroundColor DarkBlue
    Write-Host "=====================================" -ForegroundColor Cyan -BackgroundColor DarkBlue
    Write-Host ""
}

function Check-Tools {
    Write-Host "Checking required tools..." -ForegroundColor Yellow
    
    # Check Git
    $gitPath = Get-Command git -ErrorAction SilentlyContinue
    if (-not $gitPath) {
        # Try common Git installation paths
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
                $gitPath = $path
                break
            }
        }
        
        if (-not $gitPath) {
            Write-Host "❌ Error: Git not found, please install Git first" -ForegroundColor Red
            Read-Host "Press any key to exit..."
            Exit 1
        }
    }
    Write-Host "✅ Git is ready" -ForegroundColor Green
    
    if (-not (Get-Command node -ErrorAction SilentlyContinue) -or -not (Get-Command npm -ErrorAction SilentlyContinue)) {
        Write-Host "❌ Error: Node.js or npm not found, please install Node.js 16+" -ForegroundColor Red
        Read-Host "Press any key to exit..."
        Exit 1
    }
    Write-Host "✅ Node.js and npm are ready" -ForegroundColor Green
    
    if (-not (Get-Command python -ErrorAction SilentlyContinue) -or -not (Get-Command pip -ErrorAction SilentlyContinue)) {
        Write-Host "❌ Error: Python or pip not found, please install Python 3.8+" -ForegroundColor Red
        Read-Host "Press any key to exit..."
        Exit 1
    }
    Write-Host "✅ Python and pip are ready" -ForegroundColor Green
    
    Write-Host ""
}

function Get-UserConfig {
    Write-Host "=====================================" -ForegroundColor Cyan
    Write-Host "Step 0: Configure Deployment Settings" -ForegroundColor Cyan
    Write-Host "====================================="
    Write-Host ""
    
    $global:githubUsername = Read-Host -Prompt "Enter your GitHub username"
    
    $defaultProjectName = "corpus-backend"
    $inputProjectName = Read-Host -Prompt "Enter Render project name (default: $defaultProjectName)"
    if ([string]::IsNullOrWhiteSpace($inputProjectName)) {
        $global:renderProjectName = $defaultProjectName
    } else {
        $global:renderProjectName = $inputProjectName
    }
    
    $defaultDatabaseUrl = "sqlite:///./corpus.db"
    $inputDatabaseUrl = Read-Host -Prompt "Enter database URL (default: $defaultDatabaseUrl)"
    if ([string]::IsNullOrWhiteSpace($inputDatabaseUrl)) {
        $global:databaseUrl = $defaultDatabaseUrl
    } else {
        $global:databaseUrl = $inputDatabaseUrl
    }
    
    $defaultSecretKey = [guid]::NewGuid().ToString()
    $inputSecretKey = Read-Host -Prompt "Enter secret key (default: auto generate)"
    if ([string]::IsNullOrWhiteSpace($inputSecretKey)) {
        $global:secretKey = $defaultSecretKey
    } else {
        $global:secretKey = $inputSecretKey
    }
    
    Write-Host ""
    Write-Host "Deployment configuration saved:" -ForegroundColor Yellow
    Write-Host "GitHub Username: $global:githubUsername" -ForegroundColor White
    Write-Host "Render Project Name: $global:renderProjectName" -ForegroundColor White
    Write-Host "Database URL: $global:databaseUrl" -ForegroundColor White
    Write-Host ""
    
    $confirm = Read-Host -Prompt "Confirm configuration? (Y/N)"
    if ($confirm -ine "Y") {
        Write-Host "Configuration cancelled, restarting..." -ForegroundColor Yellow
        Get-UserConfig
    }
    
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
    "name: $global:renderProjectName" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "env: python3" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "buildCommand: pip install -r requirements.txt" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "startCommand: uvicorn app.main:app --host 0.0.0.0 --port \$PORT" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "envVars:" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "  - key: DATABASE_URL" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "    value: $global:databaseUrl" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "  - key: SECRET_KEY" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "    value: $global:secretKey" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "regions:" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    "  - oregon" | Out-File -FilePath $renderConfigPath -Encoding UTF8 -Append
    
    Write-Host "Configuring backend CORS..." -ForegroundColor Yellow
    $mainPyPath = "app/main.py"
    $mainPy = Get-Content $mainPyPath -Raw
    $frontendUrl = "https://$global:githubUsername.github.io"
    $mainPy = $mainPy -replace 'allow_origins=\[.*?\]', "allow_origins=['http://localhost:3000', '$frontendUrl']"
    Set-Content -Path $mainPyPath -Value $mainPy
    
    Set-Location ..
    
    Write-Host "✅ Backend configuration completed!" -ForegroundColor Green
    Write-Host ""
}

function Deploy-Frontend {
    Write-Host "=====================================" -ForegroundColor Cyan
    Write-Host "Step 3: Deploy Frontend to GitHub Pages" -ForegroundColor Cyan
    Write-Host "====================================="
    
    Set-Location frontend
    
    Write-Host "Deploying frontend to GitHub Pages..." -ForegroundColor Yellow
    npm run deploy
    
    Set-Location ..
    
    Write-Host "✅ Frontend deployment completed!" -ForegroundColor Green
    Write-Host "Frontend URL: https://$global:githubUsername.github.io/AINOTE/" -ForegroundColor Cyan
    Write-Host ""
}

function Deploy-Backend {
    Write-Host "=====================================" -ForegroundColor Cyan
    Write-Host "Step 4: Deploy Backend to Render" -ForegroundColor Cyan
    Write-Host "====================================="
    
    Write-Host "Please complete these steps manually:" -ForegroundColor Yellow
    Write-Host "1. Visit https://render.com/ and login" -ForegroundColor White
    Write-Host "2. Click 'New' -> 'Web Service'" -ForegroundColor White
    Write-Host "3. Select your GitHub repository" -ForegroundColor White
    Write-Host "4. Select the backend directory" -ForegroundColor White
    Write-Host "5. Use default settings, click 'Create Web Service'" -ForegroundColor White
    Write-Host ""
    Write-Host "Backend URL: https://$global:renderProjectName.onrender.com" -ForegroundColor Cyan
    Write-Host ""
    
    Read-Host "Press any key to continue..."
}

function Complete-Deployment {
    Write-Host "=====================================" -ForegroundColor Cyan
    Write-Host "Deployment Complete!" -ForegroundColor Cyan
    Write-Host "====================================="
    Write-Host ""
    Write-Host "🎉 Deployment successful!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Frontend URL: https://$global:githubUsername.github.io/AINOTE/" -ForegroundColor Cyan
    Write-Host "Backend URL: https://$global:renderProjectName.onrender.com" -ForegroundColor Cyan
    Write-Host ""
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
Get-UserConfig
Configure-Frontend
Configure-Backend
Deploy-Frontend
Deploy-Backend
Complete-Deployment
