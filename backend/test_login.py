import requests

def test_login():
    # 测试登录API
    login_url = "http://localhost:8001/auth/token"
    
    # 测试管理员用户登录
    test_data = {
        "username": "admin",
        "password": "admin"
    }
    
    print(f"测试登录: {test_data}")
    
    try:
        response = requests.post(login_url, data=test_data)
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.json()}")
        
        if response.status_code == 200:
            print("登录成功!")
        else:
            print("登录失败!")
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == "__main__":
    test_login()
