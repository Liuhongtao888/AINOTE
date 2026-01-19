# 测试多字节字符密码的哈希和验证
from app.crud.user import get_password_hash, verify_password

# 测试包含多字节字符的密码场景
TEST_PASSWORDS = [
    "密码包含中文123",  # 包含中文字符
    "密码with_english",  # 中英文混合
    "パスワード日本語",  # 日文
    "안녕하세요한국어",  # 韩文
    "密码with_special_chars!@#",  # 中文+特殊字符
    "密码with_very_long_length" * 5,  # 超长中文密码
]

print("测试多字节字符密码的哈希和验证")
print("=" * 60)

for password in TEST_PASSWORDS:
    print(f"\n测试密码: '{password}'")
    print(f"密码长度: {len(password)} 字符")
    print(f"密码字节数: {len(password.encode('utf-8'))} 字节")
    
    # 生成哈希
    hashed_password = get_password_hash(password)
    print(f"哈希密码: {hashed_password}")
    print(f"哈希长度: {len(hashed_password)} 字节")
    
    # 测试验证
    is_valid = verify_password(password, hashed_password)
    print(f"验证结果: {'成功' if is_valid else '失败'}")
    
    if not is_valid:
        print("⚠️  验证失败!")

# 测试密码截断
print("\n" + "=" * 60)
print("测试密码截断逻辑")

long_password = "密码包含中文" * 20  # 非常长的中文密码
print(f"原始密码: '{long_password}'")
print(f"原始密码长度: {len(long_password)} 字符")
print(f"原始密码字节数: {len(long_password.encode('utf-8'))} 字节")

# 截断密码
password_bytes = long_password.encode('utf-8')[:72]
truncated_password = password_bytes.decode('utf-8', 'ignore')

print(f"截断后密码: '{truncated_password}'")
print(f"截断后密码长度: {len(truncated_password)} 字符")
print(f"截断后密码字节数: {len(truncated_password.encode('utf-8'))} 字节")

# 测试截断后的密码验证
hashed_password = get_password_hash(long_password)
is_valid = verify_password(long_password, hashed_password)
print(f"使用原始密码验证: {'成功' if is_valid else '失败'}")

is_valid_truncated = verify_password(truncated_password, hashed_password)
print(f"使用截断密码验证: {'成功' if is_valid_truncated else '失败'}")

print("\n测试完成!")
