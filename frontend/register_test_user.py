import requests

# 注册用户
register_data = {
    "username": "testuser",
    "email": "test@example.com",
    "password": "testpassword123"
}

register_response = requests.post("http://localhost:8001/auth/register", json=register_data)
print(f"注册请求状态码: {register_response.status_code}")
print(f"注册请求响应: {register_response.text}")
