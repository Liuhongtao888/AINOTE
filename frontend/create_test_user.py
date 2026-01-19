import requests
import json

# 创建测试用户
create_user_data = {
    "username": "testuser",
    "email": "test@example.com",
    "password": "test123",
    "is_admin": True
}

create_response = requests.post("http://localhost:8001/auth/register", headers={"Content-Type": "application/json"}, data=json.dumps(create_user_data))
print(f"创建用户状态码: {create_response.status_code}")
print(f"创建用户响应: {create_response.text}")

# 登录获取token
login_data = {
    "username": "testuser",
    "password": "test123"
}

login_response = requests.post("http://localhost:8001/auth/token", data=login_data)
print(f"登录状态码: {login_response.status_code}")
print(f"登录响应: {login_response.text}")
