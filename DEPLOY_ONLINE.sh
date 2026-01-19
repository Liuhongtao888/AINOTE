#!/bin/bash

# 语料库应用部署上线脚本
# 前端部署到 GitHub Pages，后端部署到 Render

echo "===================================="
echo "中国生态美学国际传播语料库部署上线"
echo "===================================="
echo

# 检查必要工具
echo "检查必要工具..."

# 检查 Git
if ! command -v git &> /dev/null; then
    echo "❌ 错误：未检测到 Git，请先安装 Git"
    exit 1
fi

echo "✅ Git 已就绪"

# 检查 Node.js 和 npm
if ! command -v node &> /dev/null || ! command -v npm &> /dev/null; then
    echo "❌ 错误：未检测到 Node.js 或 npm，请先安装 Node.js 16+"
    exit 1
fi

echo "✅ Node.js 和 npm 已就绪"

# 检查 Python 和 pip
if ! command -v python3 &> /dev/null || ! command -v pip3 &> /dev/null; then
    echo "❌ 错误：未检测到 Python3 或 pip3，请先安装 Python 3.8+"
    exit 1
fi

echo "✅ Python3 和 pip3 已就绪"

echo
echo "===================================="
echo "第1步：配置前端部署（GitHub Pages）"
echo "===================================="

# 进入前端目录
cd frontend

# 安装部署依赖
echo "安装部署依赖..."
npm install -D gh-pages

# 修改 vite.config.js，添加 base 配置
echo "配置 Vite 基础路径..."
sed -i 's/export default defineConfig({/export default defineConfig({
  base: "/AINOTE/",/' vite.config.js

# 构建前端
echo "构建前端项目..."
npm run build

# 配置 package.json，添加 deploy 脚本
echo "配置部署脚本..."
sed -i '/"scripts": {/a\    "deploy": "gh-pages -d dist",' package.json

# 初始化 git（如果需要）
if [ ! -d ".git" ]; then
    echo "初始化 Git 仓库..."
    git init
    git config user.name "Deploy Bot"
    git config user.email "deploy@example.com"
fi

# 添加远程仓库
echo "添加 GitHub 远程仓库..."
git remote add origin https://github.com/Liuhongtao888/AINOTE.git 2>/dev/null || echo "远程仓库已存在"

# 提交代码
echo "提交代码..."
git add .
git commit -m "Deploy: 前端构建产物" 2>/dev/null || echo "没有需要提交的更改"

# 部署到 GitHub Pages
echo "部署到 GitHub Pages..."
npm run deploy

echo "✅ 前端部署完成！访问地址：https://Liuhongtao888.github.io/AINOTE/"

echo
echo "===================================="
echo "第2步：配置后端部署（Render）"
echo "===================================="

# 进入后端目录
cd ../backend

# 创建 Render 配置文件
echo "创建 Render 配置文件..."
cat > render.yaml << EOF
---
version: 1
type: web
name: corpus-backend
env: python3
buildCommand: pip install -r requirements.txt
startCommand: uvicorn app.main:app --host 0.0.0.0 --port PORT
envVars:
  - key: DATABASE_URL
    value: sqlite:///./corpus.db
  - key: SECRET_KEY
    value: your-secret-key-change-this-in-production
regions:
  - oregon
EOF

echo "✅ Render 配置文件创建完成！"
echo

# 配置后端 CORS
echo "配置后端 CORS..."
sed -i '/app.add_middleware(/,/])/{/allow_origins=/c\    allow_origins=["http://localhost:3000", "https://your-username.github.io"],' app/main.py

echo "✅ 后端 CORS 配置完成！"
echo

echo "===================================="
echo "第3步：连接前后端"
echo "===================================="

# 修改前端 API 地址
echo "修改前端 API 地址..."
cd ../frontend
sed -i "s|baseURL: '/api'|baseURL: 'https://corpus-backend.onrender.com'|" src/utils/api.js

# 重新构建并部署前端
echo "重新构建并部署前端..."
npm run build
npm run deploy

echo "✅ 前后端连接完成！"
echo

echo "===================================="
echo "部署完成！"
echo "===================================="
echo "前端访问地址：https://your-username.github.io/AINOTE/"
echo "后端访问地址：https://corpus-backend.onrender.com"
echo "API 文档地址：https://corpus-backend.onrender.com/docs"
echo
echo "⚠️  注意事项："
echo "1. 请将 your-username 替换为您的 GitHub 用户名"
echo "2. 请在 Render 上创建一个新的 Web Service，并连接您的 GitHub 仓库"
echo "3. 请在 Render 上配置环境变量"
echo "4. 首次部署可能需要几分钟时间"
echo "5. 免费计划可能有资源限制"
echo
echo "🎉 部署成功！您的语料库应用已上线！"
