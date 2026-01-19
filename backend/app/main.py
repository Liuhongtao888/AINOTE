from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from . import database
from .routers import corpus, auth

app = FastAPI(title="中国生态美学国际传播语料库 API",
              description="提供语料库的增删改查和高级查询功�?,
              version="1.0.0")

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:3000', 'https://Liuhongtao888.github.io'],  # 允许前端React应用的URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 数据库连接由SessionLocal管理，无需显式connect/disconnect
# SQLAlchemy会自动管理连接池

# 包含路由
app.include_router(auth.router, prefix="/auth", tags=["认证"])
app.include_router(corpus.router, prefix="/corpus", tags=["语料�?])

@app.get("/")
def read_root():
    return {"message": "中国生态美学国际传播语料库 API"}

