@echo off

REM 语料库应用一键启动脚本
REM 同时启动前端和后端服务

echo ====================================
echo 中国生态美学国际传播语料库一键启动
echo ====================================
echo.

REM 设置颜色
echo 设置控制台颜色...
color 0A

REM 检查Python环境
echo 检查Python环境...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误：未检测到Python环境，请先安装Python 3.8+
    pause
    exit /b 1
)
echo Python环境已就绪

REM 检查Node.js环境
echo 检查Node.js环境...
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误：未检测到Node.js环境，请先安装Node.js 16+
    pause
    exit /b 1
)
echo Node.js环境已就绪

echo.
echo ====================================
echo 正在启动后端服务 (FastAPI)
echo ====================================
echo 后端服务将在 http://localhost:8001 启动
start "Backend Server" cmd /k "cd backend && python -m uvicorn app.main:app --host 0.0.0.0 --port 8001 --reload"

REM 等待后端服务启动
echo 等待后端服务初始化...
timeout /t 3 /nobreak >nul

echo.
echo ====================================
echo 正在启动前端服务 (React + Vite)
echo ====================================
echo 前端服务将在 http://localhost:3000 启动
start "Frontend Server" cmd /k "cd frontend && npm run dev"

REM 等待前端服务启动
echo 等待前端服务初始化...
timeout /t 3 /nobreak >nul

echo.
echo ====================================
echo 服务启动完成！
echo ====================================
echo 前端访问地址：http://localhost:3000
echo 后端访问地址：http://localhost:8001
echo API文档地址：http://localhost:8001/docs
echo.
echo 注意：
echo 1. 两个命令窗口已打开，请勿关闭
echo 2. 前端服务需要等待依赖安装完成
echo 3. 首次启动可能需要几分钟时间
echo.
echo 按任意键打开前端页面...
pause >nul
start http://localhost:3000

exit /b 0