import requests
import json

# 登录获取token
login_data = {
    "username": "admin",
    "password": "admin123"
}

login_response = requests.post("http://localhost:8001/auth/token", data=login_data)
if login_response.status_code == 200:
    token = login_response.json()["access_token"]
    print(f"获取token成功: {token}")
    
    # 使用token编辑语料
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    edit_data = {
        "title": "测试编辑",
        "author": "测试作者",
        "source": "测试来源",
        "date": "2023-01-01T00:00:00Z",
        "category": "测试分类",
        "keywords": ["测试", "编辑"],
        "language_types": ["zh"],
        "medium": "测试媒介",
        "region": "测试区域",
        "contents": [{"language": "zh", "content": "测试内容"}],
        "tags": ["测试标签"]
    }
    
    # 先获取语料列表，找到一个存在的语料ID
    corpus_list_response = requests.get("http://localhost:8001/corpus/search/advanced?limit=1", headers=headers)
    if corpus_list_response.status_code == 200:
        corpora = corpus_list_response.json()
        if corpora:
            corpus_id = corpora[0]["id"]
            print(f"找到语料ID: {corpus_id}")
            
            # 编辑语料
            edit_response = requests.put(f"http://localhost:8001/corpus/{corpus_id}", headers=headers, data=json.dumps(edit_data))
            print(f"编辑请求状态码: {edit_response.status_code}")
            print(f"编辑请求响应: {edit_response.text}")
        else:
            print("没有找到语料")
    else:
        print(f"获取语料列表失败: {corpus_list_response.status_code} - {corpus_list_response.text}")
else:
    print(f"登录失败: {login_response.status_code} - {login_response.text}")
