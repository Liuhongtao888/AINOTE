from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Any
from datetime import datetime

# 语料内容相关schemas
class CorpusContentCreate(BaseModel):
    language: str = Field(..., description="语言类型，如zh、en")
    content: str = Field(..., description="语料内容")

class CorpusContentUpdate(BaseModel):
    content: str = Field(..., description="更新后的语料内容")

class CorpusContent(BaseModel):
    id: int
    language: str
    content: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# 标签相关schemas
class TagCreate(BaseModel):
    name: str = Field(..., description="标签名称")
    description: Optional[str] = Field(None, description="标签描述")

class Tag(BaseModel):
    id: int
    name: str
    description: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True

# 语料相关schemas
class CorpusBase(BaseModel):
    title: str = Field(..., description="语料标题")
    author: Optional[str] = Field(None, description="作者")
    source: Optional[str] = Field(None, description="来源")
    date: Optional[datetime] = Field(None, description="发布日期")
    category: Optional[str] = Field(None, description="分类")
    keywords: Optional[List[str]] = Field(None, description="关键词列表")
    language_types: List[str] = Field(..., description="包含的语言类型")
    medium: Optional[str] = Field(None, description="传播媒介")
    region: Optional[str] = Field(None, description="传播区域")

class CorpusCreate(CorpusBase):
    contents: List[CorpusContentCreate] = Field(..., description="多语种内容列表")
    tags: Optional[List[str]] = Field(None, description="标签列表")

class CorpusUpdate(BaseModel):
    title: Optional[str] = Field(None, description="语料标题")
    author: Optional[str] = Field(None, description="作者")
    source: Optional[str] = Field(None, description="来源")
    date: Optional[datetime] = Field(None, description="发布日期")
    category: Optional[str] = Field(None, description="分类")
    keywords: Optional[List[str]] = Field(None, description="关键词列表")
    language_types: Optional[List[str]] = Field(None, description="包含的语言类型")
    medium: Optional[str] = Field(None, description="传播媒介")
    region: Optional[str] = Field(None, description="传播区域")
    contents: Optional[List[CorpusContentCreate]] = Field(None, description="更新的多语种内容列表")
    tags: Optional[List[str]] = Field(None, description="更新的标签列表")

class Corpus(CorpusBase):
    id: int
    created_at: datetime
    updated_at: datetime
    contents: List[CorpusContent]
    tags: List[Tag]
    
    class Config:
        from_attributes = True

# 语料查询参数
class CorpusSearchParams(BaseModel):
    title: Optional[str] = Field(None, description="标题搜索")
    author: Optional[str] = Field(None, description="作者搜索")
    source: Optional[str] = Field(None, description="来源搜索")
    category: Optional[str] = Field(None, description="分类筛选")
    keywords: Optional[str] = Field(None, description="关键词搜索")
    language: Optional[str] = Field(None, description="语言类型筛选")
    medium: Optional[str] = Field(None, description="传播媒介筛选")
    region: Optional[str] = Field(None, description="传播区域筛选")
    date_from: Optional[datetime] = Field(None, description="起始日期")
    date_to: Optional[datetime] = Field(None, description="结束日期")
    tag: Optional[str] = Field(None, description="标签筛选")
    skip: int = Field(0, ge=0, description="跳过的记录数")
    limit: int = Field(10, ge=1, le=100, description="返回的记录数")
