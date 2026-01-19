import sqlite3
from passlib.context import CryptContext

# 初始化密码哈希器
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# 管理员用户信息
username = "admin"
password = "admin"
email = "admin@example.com"
is_admin = True

# 生成密码哈希
hashed_password = pwd_context.hash(password)

# 连接到SQLite数据库
conn = sqlite3.connect('backend/corpus.db')
cursor = conn.cursor()

# 检查admin用户是否已存在
cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
existing_user = cursor.fetchone()

if existing_user:
    # 更新现有admin用户
    cursor.execute("""
    UPDATE users 
    SET hashed_password = ?, email = ?, is_admin = ?
    WHERE username = ?
    """, (hashed_password, email, is_admin, username))
    print(f"已更新admin用户信息")
else:
    # 创建新的admin用户
    cursor.execute("""
    INSERT INTO users (username, email, hashed_password, is_active, is_admin)
    VALUES (?, ?, ?, ?, ?)
    """, (username, email, hashed_password, True, is_admin))
    print(f"已创建admin用户")

# 提交更改
conn.commit()

# 验证结果
cursor.execute("SELECT username, is_admin FROM users WHERE username = ?", (username,))
user = cursor.fetchone()
if user:
    print(f"\n管理员用户设置成功:")
    print(f"用户名: {user[0]}")
    print(f"管理员权限: {'是' if user[1] else '否'}")
    print(f"密码: {password}")

# 关闭连接
conn.close()