# 免费部署上线网页指南

本指南将帮助您免费部署前后端分离的语料库应用，基于当前项目的React前端和FastAPI后端配置。

## 一、技术栈分析

### 前端
- React 18 + Vite
- 构建产物：`frontend/dist/`
- API代理：`/api` → `http://localhost:8001`

### 后端
- FastAPI
- 依赖：`backend/requirements.txt`
- 启动命令：`uvicorn app.main:app --host 0.0.0.0 --port 8001`

## 二、免费部署平台选择

### 前端部署选项
1. **GitHub Pages** - 最稳定的静态网站托管
2. **Vercel** - 对React/Vite有良好支持，自动部署
3. **Netlify** - 简洁易用，支持自动部署

### 后端部署选项
1. **Render** - 免费计划支持FastAPI，每月750小时运行时间
2. **Fly.io** - 免费计划支持小流量应用
3. **Railway** - 免费计划支持多种语言框架

## 三、完整部署方案（推荐）

### 方案：GitHub Pages（前端） + Render（后端）

#### 1. 前端部署（GitHub Pages）

**步骤1：创建GitHub仓库**
- 登录GitHub，创建新仓库（如：`corpus-frontend`）
- 将前端代码推送到该仓库

**步骤2：修改Vite配置**
```javascript
// frontend/vite.config.js
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  base: '/corpus-frontend/', // GitHub仓库名称
  server: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://localhost:8001',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, '')
      }
    }
  },
  build: {
    outDir: 'dist',
    sourcemap: true
  }
});
```

**步骤3：构建前端**
```bash
cd frontend
npm run build
```

**步骤4：部署到GitHub Pages**
- 使用`gh-pages`工具自动部署：
  ```bash
  npm install gh-pages --save-dev
  ```
- 在`package.json`中添加脚本：
  ```json
  "scripts": {
    "deploy": "gh-pages -d dist"
  }
  ```
- 执行部署：
  ```bash
  npm run deploy
  ```

**前端访问地址**：`https://your-username.github.io/corpus-frontend/`

#### 2. 后端部署（Render）

**步骤1：创建Render账号**
- 访问 https://render.com/ 注册账号

**步骤2：创建Web Service**
- 点击"New" → "Web Service"
- 连接GitHub仓库（选择包含后端代码的仓库）

**步骤3：配置部署选项**
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- **Runtime**: Python 3.9或更高版本
- **Environment Variables**（如果需要）：
  ```
  DATABASE_URL=sqlite:///./corpus.db
  SECRET_KEY=your-secret-key
  ```

**步骤4：部署完成**
- 获取后端API地址（如：`https://corpus-backend.onrender.com`）

#### 3. 前后端连接

**修改前端API配置**：
```javascript
// frontend/src/utils/api.js
import axios from 'axios';

const api = axios.create({
  baseURL: 'https://corpus-backend.onrender.com', // Render后端地址
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
});

// 请求和响应拦截器保持不变

export default api;
```

**重新构建前端**：
```bash
cd frontend
npm run build
npm run deploy
```

**修改后端CORS配置**：
```python
# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "https://your-username.github.io"  # 添加GitHub Pages域名
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## 四、其他免费部署方案

### 方案2：Vercel（前端） + Fly.io（后端）

#### 前端部署（Vercel）
- 导入GitHub仓库到Vercel
- 自动检测Vite配置，无需额外设置
- 部署完成后获取域名

#### 后端部署（Fly.io）
- 安装Fly CLI：`npm install -g @flydotio/cli`
- 登录：`fly auth login`
- 初始化：`fly launch`（在backend目录下）
- 部署：`fly deploy`

### 方案3：Netlify（前端） + Railway（后端）

#### 前端部署（Netlify）
- 导入GitHub仓库
- 配置构建命令：`npm run build`
- 配置发布目录：`dist`

#### 后端部署（Railway）
- 导入GitHub仓库
- 自动检测FastAPI配置
- 设置环境变量
- 部署完成

## 五、部署注意事项

### 1. 数据库配置
- 当前项目使用SQLite，在Render等平台上需要确保文件持久化
- 免费方案建议使用SQLite或免费的PostgreSQL服务（如Supabase）

### 2. CORS配置
- 确保后端允许前端域名的跨域请求
- 生产环境不要使用通配符`*`作为allow_origins

### 3. 环境变量
- 敏感信息（如SECRET_KEY）应使用环境变量，不要硬编码
- 部署平台提供环境变量管理界面

### 4. 性能优化
- 前端：启用压缩，优化图片
- 后端：使用Gunicorn代替uvicorn（生产环境）

### 5. 监控与日志
- 定期检查部署平台的日志
- 监控应用性能和错误

## 六、常见问题解决

### 1. 前端无法访问后端API
- 检查CORS配置是否正确
- 验证后端API地址是否可访问
- 检查网络请求是否被拦截

### 2. 部署失败
- 检查构建命令是否正确
- 验证依赖是否完整
- 查看部署日志定位错误

### 3. 性能问题
- 免费平台可能有资源限制
- 考虑使用CDN加速静态资源
- 优化数据库查询

## 七、免费资源限制

| 平台 | 免费计划限制 |
|------|------------|
| GitHub Pages | 无限流量，仅静态内容 |
| Vercel | 每月100GB流量，1000个构建 |
| Render | 每月750小时运行时间 |
| Fly.io | 每月10000次请求，3GB存储 |
| Railway | 每月500小时运行时间 |

## 八、后续维护

1. **更新部署**：推送代码到GitHub，触发自动部署
2. **备份数据**：定期备份数据库文件
3. **监控性能**：关注应用响应速度和错误率
4. **安全更新**：及时更新依赖包

按照上述步骤，您可以免费部署完整的语料库应用，让用户通过互联网访问。