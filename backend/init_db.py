import os
import sys
from datetime import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.database import Base, DATABASE_URL
from app.models.corpus import Corpus, CorpusContent, Tag
from app.models.user import User
from app.crud.user import get_password_hash

# 创建数据库引擎
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
)

# 创建所有表
print("正在创建数据库表...")
Base.metadata.create_all(bind=engine)

# 创建会话
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
db = SessionLocal()

# 创建初始用户
print("正在创建初始用户...")
admin_user = User(
    username="admin",
    email="admin@example.com",
    hashed_password=get_password_hash("admin"),
    is_admin=True,
    is_active=True
)

# 检查用户是否已存在
if not db.query(User).filter(User.username == "admin").first():
    db.add(admin_user)
    db.commit()
    print("初始管理员用户创建成功：admin/admin123")
else:
    print("管理员用户已存在")

# 创建初始标签
print("正在创建初始标签...")
initial_tags = ["生态美学", "国际传播", "中国文化", "可持续发展", "生态文明"]
for tag_name in initial_tags:
    if not db.query(Tag).filter(Tag.name == tag_name).first():
        tag = Tag(name=tag_name)
        db.add(tag)

# 创建示例语料
print("正在创建示例语料...")
example_corpus = Corpus(
    title="中国生态美学的理论内涵与实践价值",
    author="张三",
    source="中国社会科学报",
    date=datetime.strptime("2023-01-15", "%Y-%m-%d"),
    category="理论研究",
    keywords=["生态美学", "中国传统哲学", "和谐共生"],
    language_types=["zh", "en"],
    medium="文章",
    region="全球"
)

# 检查语料是否已存在
if not db.query(Corpus).filter(Corpus.title == "中国生态美学的理论内涵与实践价值").first():
    db.add(example_corpus)
    db.commit()
    db.refresh(example_corpus)
    
    # 添加中文内容
    zh_content = CorpusContent(
        corpus_id=example_corpus.id,
        language="zh",
        content="中国生态美学是一种融合了中国传统哲学与现代生态理念的美学理论，强调人与自然的和谐共生。"
    )
    
    # 添加英文内容
    en_content = CorpusContent(
        corpus_id=example_corpus.id,
        language="en",
        content="Chinese ecological aesthetics is an aesthetic theory that integrates traditional Chinese philosophy with modern ecological concepts, emphasizing the harmonious coexistence between humans and nature."
    )
    
    db.add_all([zh_content, en_content])
    
    # 添加标签
    eco_tag = db.query(Tag).filter(Tag.name == "生态美学").first()
    culture_tag = db.query(Tag).filter(Tag.name == "中国文化").first()
    
    if eco_tag:
        example_corpus.tags.append(eco_tag)
    if culture_tag:
        example_corpus.tags.append(culture_tag)
    
    db.commit()
    print("示例语料创建成功")
else:
    print("示例语料已存在")

print("数据库初始化完成！")
