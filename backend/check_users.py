from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.user import User

# 创建数据库会话
db = SessionLocal()

# 查询所有用户
try:
    users = db.query(User).all()
    print("数据库中的用户:")
    print(f"共 {len(users)} 个用户")
    for user in users:
        print(f"ID: {user.id}, 用户名: {user.username}, 邮箱: {user.email}, 密码哈希: {user.hashed_password[:20]}...")
finally:
    # 关闭会话
    db.close()
