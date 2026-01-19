import requests

def test_register_and_login():
    # 测试注册和登录功能
    register_url = "http://localhost:8001/auth/register"
    login_url = "http://localhost:8001/auth/token"
    
    # 测试注册新用户
    test_user = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpassword123",
        "is_admin": False
    }
    
    print(f"测试注册新用户: {test_user['username']}")
    
    try:
        # 注册用户
        register_response = requests.post(register_url, json=test_user)
        print(f"注册响应状态码: {register_response.status_code}")
        
        if register_response.status_code == 200:
            print(f"注册成功: {register_response.json()['username']}")
            
            # 测试登录
            login_data = {
                "username": test_user["username"],
                "password": test_user["password"]
            }
            
            print(f"测试登录新用户: {login_data['username']}")
            login_response = requests.post(login_url, data=login_data)
            print(f"登录响应状态码: {login_response.status_code}")
            
            if login_response.status_code == 200:
                print(f"登录成功! 访问令牌: {login_response.json()['access_token'][:20]}...")
            else:
                print(f"登录失败: {login_response.json()}")
        else:
            print(f"注册失败: {register_response.json()}")
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == "__main__":
    test_register_and_login()
