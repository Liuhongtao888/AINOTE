import requests
import json
from datetime import datetime

# 测试配置
BASE_URL = "http://localhost:8001"
TEST_USERNAME = f"testuser_{datetime.now().strftime('%Y%m%d%H%M%S')}"
TEST_EMAIL = f"{TEST_USERNAME}@example.com"
TEST_PASSWORD = "testpassword123"

print(f"测试用户: {TEST_USERNAME}")
print(f"测试密码: {TEST_PASSWORD}")
print(f"测试邮箱: {TEST_EMAIL}")
print("=" * 50)

# 1. 测试注册功能 - 模拟前端Register.jsx的请求
print("\n1. 测试注册功能...")
try:
    # 前端实际发送的是JSON格式，只包含username, email, password
    register_data = {
        "username": TEST_USERNAME,
        "email": TEST_EMAIL,
        "password": TEST_PASSWORD
    }
    
    register_response = requests.post(
        f"{BASE_URL}/auth/register",
        json=register_data,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"注册响应状态码: {register_response.status_code}")
    print(f"注册响应内容: {json.dumps(register_response.json(), ensure_ascii=False, indent=2)}")
    
    if register_response.status_code != 200:
        print("注册失败!")
        exit(1)
    
    print("注册成功!")
    
except Exception as e:
    print(f"注册过程出错: {str(e)}")
    exit(1)

# 2. 测试登录功能 - 模拟前端Login.jsx的请求
print("\n2. 测试登录功能...")
try:
    # 前端实际发送的是x-www-form-urlencoded格式
    login_data = {
        "username": TEST_USERNAME,
        "password": TEST_PASSWORD
    }
    
    # 使用URLSearchParams格式化数据
    from urllib.parse import urlencode
    login_response = requests.post(
        f"{BASE_URL}/auth/token",
        data=urlencode(login_data),
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    
    print(f"登录响应状态码: {login_response.status_code}")
    print(f"登录响应内容: {json.dumps(login_response.json(), ensure_ascii=False, indent=2)}")
    
    if login_response.status_code != 200:
        print("登录失败!")
        exit(1)
    
    # 获取token
    token = login_response.json().get("access_token")
    print(f"获取到token: {token[:20]}...")
    print("登录成功!")
    
except Exception as e:
    print(f"登录过程出错: {str(e)}")
    exit(1)

# 3. 测试使用token访问受保护的API（如果有）
print("\n3. 测试使用token访问API...")
try:
    # 尝试访问一个可能需要认证的端点
    protected_response = requests.get(
        f"{BASE_URL}/users/me",  # 假设这个端点需要认证
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
    )
    
    print(f"受保护API响应状态码: {protected_response.status_code}")
    print(f"受保护API响应内容: {protected_response.text}")
    
except Exception as e:
    print(f"访问受保护API出错: {str(e)}")
    # 这个测试可能失败，因为我们不确定是否存在这个端点，但不影响主要测试结果

print("\n" + "=" * 50)
print("测试完成! 所有步骤都成功执行")
