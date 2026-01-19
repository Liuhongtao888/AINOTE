# GitHub 上传文件列表

以下是需要上传到 GitHub 的文件和目录，按照优先级和类别分类：

## 1. 根目录文件

| 文件名 | 说明 |
|--------|------|
| `.gitignore` | Git 忽略配置文件 |
| `README.md` | 项目说明文档（如果没有，建议创建） |
| `DEPLOY_ONLINE.sh` | 一键部署脚本 |
| `start_all.bat` | Windows 一键启动脚本 |
| `FREE_DEPLOYMENT_GUIDE.md` | 免费部署指南 |
| `STARTUP_GUIDE.md` | 启动命令指南 |
| `README_DEPLOYMENT.md` | 部署指南 |

## 2. 前端目录 (`frontend/`)

| 文件名 | 说明 |
|--------|------|
| `frontend/package.json` | 前端依赖配置 |
| `frontend/package-lock.json` | 依赖版本锁定文件 |
| `frontend/vite.config.js` | Vite 构建配置 |
| `frontend/index.html` | 前端入口 HTML |
| `frontend/src/` | 前端源代码目录 |
| `frontend/src/App.jsx` | 应用主组件 |
| `frontend/src/main.jsx` | 应用入口文件 |
| `frontend/src/components/` | React 组件目录 |
| `frontend/src/utils/` | 工具函数目录 |
| `frontend/src/contexts/` | React Context 目录 |
| `frontend/src/App.css` | 应用样式 |
| `frontend/src/index.css` | 全局样式 |

## 3. 后端目录 (`backend/`)

| 文件名 | 说明 |
|--------|------|
| `backend/requirements.txt` | 后端依赖列表 |
| `backend/app/` | 后端源代码目录 |
| `backend/app/main.py` | FastAPI 应用入口 |
| `backend/app/database.py` | 数据库配置 |
| `backend/app/core/` | 核心功能模块 |
| `backend/app/crud/` | 数据库操作模块 |
| `backend/app/models/` | 数据模型 |
| `backend/app/routers/` | API 路由 |
| `backend/app/schemas/` | 数据验证模式 |
| `backend/init_db.py` | 数据库初始化脚本 |
| `backend/render.yaml` | Render 部署配置 |

## 4. 排除文件（无需上传）

根据 `.gitignore` 配置，以下文件无需上传到 GitHub：

### 前端排除文件
- `node_modules/` - npm 依赖目录
- `dist/` - 构建输出目录
- `.env*` - 环境变量文件
- `.idea/`, `.vscode/` - IDE 配置
- `npm-debug.log*` - npm 日志文件

### 后端排除文件
- `__pycache__/` - Python 字节码缓存
- `*.py[cod]` - 编译后的 Python 文件
- `*.db` - 数据库文件（如 `corpus.db`、`test.db`）
- `*.sqlite3` - SQLite 数据库文件
- `*.log` - 日志文件

## 5. 上传建议

1. **创建清晰的目录结构**：保持前后端分离的目录结构
2. **添加 README.md**：详细说明项目功能、技术栈和使用方法
3. **版本控制**：定期提交代码，使用有意义的提交信息
4. **分支管理**：使用 `main` 分支作为稳定分支，`dev` 分支用于开发
5. **CI/CD 配置**：添加 GitHub Actions 配置，实现自动构建和部署

## 6. 首次上传步骤

```bash
# 初始化 Git 仓库
git init

# 添加所有需要上传的文件
git add .

# 提交代码
git commit -m "Initial commit"

# 添加远程仓库
git remote add origin https://github.com/your-username/AINOTE.git

# 推送到 GitHub
git push -u origin main
```

## 7. 后续更新步骤

```bash
# 添加修改的文件
git add .

# 提交代码
git commit -m "Update: 描述你的修改"

# 推送到 GitHub
git push
```

通过以上文件列表，您可以确保将项目的核心代码和配置文件上传到 GitHub，同时排除不必要的依赖和临时文件。