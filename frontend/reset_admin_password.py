import sqlite3
from passlib.context import CryptContext

# 初始化密码哈希器
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# 新密码和哈希值
new_password = "admin123"
hashed_password = pwd_context.hash(new_password)

# 连接到SQLite数据库
conn = sqlite3.connect('backend/corpus.db')
cursor = conn.cursor()

# 更新admin用户的密码
cursor.execute("UPDATE users SET hashed_password = ? WHERE username = ?", (hashed_password, "admin"))

# 提交更改
conn.commit()

print(f"已更新admin用户密码为: {new_password}")
print(f"新的哈希密码: {hashed_password}")

# 验证更新是否成功
cursor.execute("SELECT username, hashed_password FROM users WHERE username = ?", ("admin",))
user = cursor.fetchone()
if user:
    print(f"\n数据库中的admin用户信息:")
    print(f"用户名: {user[0]}")
    print(f"哈希密码: {user[1]}")
    print(f"验证结果: {pwd_context.verify(new_password, user[1])}")

# 关闭连接
conn.close()
