import sqlite3

# 连接到SQLite数据库
conn = sqlite3.connect('backend/corpus.db')
cursor = conn.cursor()

# 查询用户表
cursor.execute("SELECT id, username, email, hashed_password, is_admin FROM users")
users = cursor.fetchall()

print("用户列表:")
for user in users:
    print(f"ID: {user[0]}, Username: {user[1]}, Email: {user[2]}, Hashed Password: {user[3]}, Is Admin: {user[4]}")

# 关闭连接
conn.close()
