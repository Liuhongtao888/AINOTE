# 测试密码哈希和验证逻辑
from passlib.context import CryptContext
from datetime import datetime

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# 测试各种密码场景
TEST_PASSWORDS = [
    "simple123",
    "password_with_special_chars!@#$%^&*()",
    "password_with_very_long_length" * 5,  # 超长密码
    "123456",  # 简单密码
    "password123",
    "TestPassword123",  # 大小写混合
    "密码包含中文",  # 包含中文
    "password_with_spaces ",  # 包含空格
]

print("测试密码哈希和验证逻辑")
print("=" * 60)

for password in TEST_PASSWORDS:
    print(f"\n测试密码: '{password}'")
    print(f"密码长度: {len(password)} 字节")
    
    # 测试哈希生成
    try:
        # 按照crud.user.py中的方式截断密码
        truncated_password = password[:72]
        hashed_password = pwd_context.hash(truncated_password)
        print(f"哈希密码: {hashed_password}")
        print(f"哈希长度: {len(hashed_password)} 字节")
        
        # 测试验证
        is_valid = pwd_context.verify(password, hashed_password)
        print(f"验证结果: {'成功' if is_valid else '失败'}")
        
        if not is_valid:
            print("⚠️  验证失败!")
            
    except Exception as e:
        print(f"⚠️  处理错误: {str(e)}")

# 测试用户名处理
print("\n" + "=" * 60)
print("测试用户名处理")
TEST_USERNAMES = [
    "testuser",
    "TestUser",  # 大写
    "test_user",  # 下划线
    "test-user",  # 连字符
    "test.user",  # 点
    "testuser123",  # 数字
]

# 模拟数据库查询
class MockUser:
    def __init__(self, username, hashed_password):
        self.username = username
        self.hashed_password = hashed_password

mock_users = []
for username in TEST_USERNAMES:
    # 创建模拟用户
    hashed_password = pwd_context.hash("password123")
    mock_users.append(MockUser(username=username, hashed_password=hashed_password))

# 测试用户名查找
print("\n测试用户名查找:")
for username in TEST_USERNAMES:
    # 模拟get_user_by_username函数
    found_user = next((u for u in mock_users if u.username == username), None)
    print(f"查找用户名 '{username}': {'找到' if found_user else '未找到'}")
    
    # 测试大小写敏感性
    found_user_case_insensitive = next((u for u in mock_users if u.username.lower() == username.lower()), None)
    print(f"大小写不敏感查找 '{username}': {'找到' if found_user_case_insensitive else '未找到'}")

print("\n测试完成!")
