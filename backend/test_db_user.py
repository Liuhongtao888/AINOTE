# 直接访问数据库检查用户数据
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.user import User
from app.crud.user import verify_password
import os

# 检查两个数据库文件
DATABASE_FILES = [
    "corpus.db",  # 应用数据库
    "test.db"     # 测试数据库
]

def check_database(db_url):
    print(f"\n检查数据库: {db_url}")
    print("-" * 40)
    
    try:
        engine = create_engine(db_url, connect_args={"check_same_thread": False})
        SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
        db = SessionLocal()
        
        # 获取所有用户
        users = db.query(User).all()
        print(f"数据库中共有 {len(users)} 个用户")
        
        if not users:
            print("数据库中没有用户数据")
            return
        
        # 显示每个用户的详细信息
        for i, user in enumerate(users, 1):
            print(f"\n用户 {i}:")
            print(f"  ID: {user.id}")
            print(f"  用户名: {user.username}")
            print(f"  邮箱: {user.email}")
            print(f"  哈希密码: {user.hashed_password}")
            print(f"  哈希密码长度: {len(user.hashed_password)}")
            print(f"  是否激活: {user.is_active}")
            print(f"  是否管理员: {user.is_admin}")
            
            # 测试密码验证
            # 尝试常用密码
            test_passwords = ['testpassword123', 'password123', '123456', 'test123']
            for password in test_passwords:
                is_valid = verify_password(password, user.hashed_password)
                if is_valid:
                    print(f"  ✅ 验证密码 '{password}': 成功")
                    break
            else:
                print(f"  ❌ 所有测试密码都验证失败")
        
        db.close()
        return True
        
    except Exception as e:
        print(f"访问数据库时出错: {str(e)}")
        return False

def main():
    print("直接访问数据库检查用户数据")
    print("=" * 60)
    
    for db_file in DATABASE_FILES:
        db_url = f"sqlite:///./{db_file}"
        check_database(db_url)

if __name__ == "__main__":
    main()
