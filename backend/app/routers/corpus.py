from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from datetime import datetime
from ..database import get_db
from ..crud.corpus import (
    get_corpora,
    get_corpus,
    create_corpus,
    update_corpus,
    delete_corpus,
    search_corpora,
    get_corpus_statistics
)
from ..schemas.corpus import Corpus, CorpusCreate, CorpusUpdate
from ..core.security import verify_token
from ..crud.user import get_user_by_username
from ..routers.auth import oauth2_scheme

router = APIRouter()

# 获取当前用户
def get_current_user(db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="无法验证凭据",
        headers={"WWW-Authenticate": "Bearer"},
    )
    token_data = verify_token(token, credentials_exception)
    user = get_user_by_username(db, username=token_data.username)
    if user is None:
        raise credentials_exception
    return user

# 获取所有语料
@router.get("/", response_model=List[Corpus])
def read_corpora(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_corpora(db, skip=skip, limit=limit)

# 根据ID获取语料
@router.get("/{corpus_id}", response_model=Corpus)
def read_corpus(corpus_id: int, db: Session = Depends(get_db)):
    db_corpus = get_corpus(db, corpus_id=corpus_id)
    if db_corpus is None:
        raise HTTPException(status_code=404, detail="语料未找到")
    return db_corpus

# 创建语料
@router.post("/", response_model=Corpus)
def create_corpus_item(corpus: CorpusCreate, db: Session = Depends(get_db), current_user: dict = Depends(get_current_user)):
    return create_corpus(db=db, corpus=corpus)

# 更新语料
@router.put("/{corpus_id}", response_model=Corpus)
def update_corpus_item(corpus_id: int, corpus: CorpusUpdate, db: Session = Depends(get_db), current_user: dict = Depends(get_current_user)):
    db_corpus = update_corpus(db=db, corpus_id=corpus_id, corpus=corpus)
    if db_corpus is None:
        raise HTTPException(status_code=404, detail="语料未找到")
    return db_corpus

# 删除语料
@router.delete("/{corpus_id}", response_model=Corpus)
def delete_corpus_item(corpus_id: int, db: Session = Depends(get_db), current_user: dict = Depends(get_current_user)):
    db_corpus = delete_corpus(db=db, corpus_id=corpus_id)
    if db_corpus is None:
        raise HTTPException(status_code=404, detail="语料未找到")
    return db_corpus

# 高级搜索语料
@router.get("/search/advanced", response_model=List[Corpus])
def advanced_search(
    title: Optional[str] = Query(None, description="标题搜索"),
    author: Optional[str] = Query(None, description="作者搜索"),
    source: Optional[str] = Query(None, description="来源搜索"),
    category: Optional[str] = Query(None, description="分类筛选"),
    keywords: Optional[str] = Query(None, description="关键词搜索"),
    language: Optional[str] = Query(None, description="语言类型筛选"),
    medium: Optional[str] = Query(None, description="传播媒介筛选"),
    region: Optional[str] = Query(None, description="传播区域筛选"),
    date_from: Optional[datetime] = Query(None, description="起始日期"),
    date_to: Optional[datetime] = Query(None, description="结束日期"),
    tag: Optional[str] = Query(None, description="标签筛选"),
    search_mode: Optional[str] = Query("fuzzy", description="查询模式: fuzzy(模糊查询), exact(精准查询)"),
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(10, ge=1, le=100, description="返回的记录数"),
    db: Session = Depends(get_db)
):
    search_params = {
        "title": title,
        "author": author,
        "source": source,
        "category": category,
        "keywords": keywords,
        "language": language,
        "medium": medium,
        "region": region,
        "date_from": date_from,
        "date_to": date_to,
        "tag": tag,
        "search_mode": search_mode,
        "skip": skip,
        "limit": limit
    }
    return search_corpora(db, **search_params)

# 获取语料统计信息
@router.get("/statistics", response_model=Dict[str, Any])
def read_statistics(db: Session = Depends(get_db)):
    return get_corpus_statistics(db)
