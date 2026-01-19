from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Table, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..database import Base

# 语料-标签关联表
corpus_tag_association = Table(
    "corpus_tag",
    Base.metadata,
    Column("corpus_id", Integer, ForeignKey("corpora.id")),
    Column("tag_id", Integer, ForeignKey("tags.id"))
)

class Corpus(Base):
    __tablename__ = "corpora"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    author = Column(String)
    source = Column(String)
    date = Column(DateTime)
    category = Column(String, index=True)
    keywords = Column(JSON)  # 关键词列表
    language_types = Column(JSON)  # 包含的语言类型，如["zh", "en"]
    medium = Column(String)  # 传播媒介
    region = Column(String)  # 传播区域
    impact = Column(JSON)  # 影响力指标
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # 关系
    contents = relationship("CorpusContent", back_populates="corpus", cascade="all, delete-orphan")
    tags = relationship("Tag", secondary=corpus_tag_association, back_populates="corpora")

class CorpusContent(Base):
    __tablename__ = "corpus_contents"
    
    id = Column(Integer, primary_key=True, index=True)
    corpus_id = Column(Integer, ForeignKey("corpora.id"), nullable=False)
    language = Column(String, index=True, nullable=False)  # 语言类型：zh, en, fr等
    content = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # 关系
    corpus = relationship("Corpus", back_populates="contents")

class Tag(Base):
    __tablename__ = "tags"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    description = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # 关系
    corpora = relationship("Corpus", secondary=corpus_tag_association, back_populates="tags")
