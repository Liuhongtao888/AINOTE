from passlib.context import CryptContext

# 创建密码上下文，与user.py中的配置一致
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def test_password_hash():
    # 测试密码哈希和验证
    test_password = "testpassword123"
    
    # 生成哈希
    hashed = pwd_context.hash(test_password)
    print(f"原始密码: {test_password}")
    print(f"哈希密码: {hashed}")
    
    # 验证密码
    is_valid = pwd_context.verify(test_password, hashed)
    print(f"密码验证结果: {is_valid}")
    
    # 验证错误密码
    wrong_password = "wrongpassword"
    is_valid_wrong = pwd_context.verify(wrong_password, hashed)
    print(f"错误密码验证结果: {is_valid_wrong}")

if __name__ == "__main__":
    test_password_hash()
