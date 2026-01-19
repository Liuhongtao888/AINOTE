from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# 测试密码哈希和验证功能
password = "admin123"
hashed = pwd_context.hash(password)
print(f"原始密码: {password}")
print(f"哈希密码: {hashed}")
print(f"验证结果: {pwd_context.verify(password, hashed)}")

# 测试已有的哈希密码
admin_hash = "$2b$12$qTTSzHydBnob5i89.Cxc7ObeIVuQvn4w..WYvBow3bjU.ZiU7o4tO"
print(f"\n测试数据库中的admin哈希密码验证:")
print(f"验证结果: {pwd_context.verify(password, admin_hash)}")
