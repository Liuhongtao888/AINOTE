from sqlalchemy.orm import Session
from sqlalchemy import or_, and_, func
from typing import List, Optional, Dict, Any
from datetime import datetime
from ..models.corpus import Corpus, CorpusContent, Tag, corpus_tag_association
from ..schemas.corpus import CorpusCreate, CorpusUpdate

# 获取所有语料
def get_corpora(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Corpus).offset(skip).limit(limit).all()

# 根据ID获取语料
def get_corpus(db: Session, corpus_id: int):
    return db.query(Corpus).filter(Corpus.id == corpus_id).first()

# 创建语料
def create_corpus(db: Session, corpus: CorpusCreate):
    # 创建语料主记录
    db_corpus = Corpus(
        title=corpus.title,
        author=corpus.author,
        source=corpus.source,
        date=corpus.date,
        category=corpus.category,
        keywords=corpus.keywords,
        language_types=corpus.language_types,
        medium=corpus.medium,
        region=corpus.region
    )
    db.add(db_corpus)
    db.commit()
    db.refresh(db_corpus)
    
    # 创建语料内容（多语种）
    for content in corpus.contents:
        db_content = CorpusContent(
            corpus_id=db_corpus.id,
            language=content.language,
            content=content.content
        )
        db.add(db_content)
    
    # 创建或关联标签
    if corpus.tags:
        for tag_name in corpus.tags:
            tag = db.query(Tag).filter(Tag.name == tag_name).first()
            if not tag:
                tag = Tag(name=tag_name)
                db.add(tag)
                db.commit()
                db.refresh(tag)
            db_corpus.tags.append(tag)
    
    db.commit()
    db.refresh(db_corpus)
    return db_corpus

# 更新语料
def update_corpus(db: Session, corpus_id: int, corpus: CorpusUpdate):
    db_corpus = db.query(Corpus).filter(Corpus.id == corpus_id).first()
    if not db_corpus:
        return None
    
    # 更新基本信息
    update_data = corpus.dict(exclude_unset=True)
    
    # 处理内容更新
    if "contents" in update_data:
        contents = update_data.pop("contents")
        # 删除旧内容
        db.query(CorpusContent).filter(CorpusContent.corpus_id == corpus_id).delete()
        # 添加新内容
        for content in contents:
            # 确保content是字典对象
            if isinstance(content, dict):
                db_content = CorpusContent(
                    corpus_id=corpus_id,
                    language=content.get("language"),
                    content=content.get("content")
                )
                db.add(db_content)
            else:
                # 如果是模型实例，使用点符号访问
                db_content = CorpusContent(
                    corpus_id=corpus_id,
                    language=content.language,
                    content=content.content
                )
                db.add(db_content)
    
    # 处理标签更新
    if "tags" in update_data:
        tags = update_data.pop("tags")
        # 清除旧标签关联
        db_corpus.tags.clear()
        # 添加新标签
        for tag_name in tags:
            tag = db.query(Tag).filter(Tag.name == tag_name).first()
            if not tag:
                tag = Tag(name=tag_name)
                db.add(tag)
                db.commit()
                db.refresh(tag)
            db_corpus.tags.append(tag)
    
    # 更新其他字段
    for key, value in update_data.items():
        setattr(db_corpus, key, value)
    
    db.commit()
    db.refresh(db_corpus)
    return db_corpus

# 删除语料
def delete_corpus(db: Session, corpus_id: int):
    db_corpus = db.query(Corpus).filter(Corpus.id == corpus_id).first()
    if not db_corpus:
        return None
    db.delete(db_corpus)
    db.commit()
    return db_corpus

# 高级搜索语料
def search_corpora(db: Session, **kwargs):
    query = db.query(Corpus)
    
    # 获取查询模式，默认为模糊查询
    search_mode = kwargs.get("search_mode", "fuzzy")
    
    # 检查是否有任何搜索条件
    search_fields = ["title", "author", "source", "category", "keywords", "language", "medium", "region", "date_from", "date_to", "tag"]
    has_search_condition = any(kwargs.get(field) is not None for field in search_fields)
    
    # 如果没有任何搜索条件，返回空列表
    if not has_search_condition:
        return []
    
    # 搜索条件
    if kwargs.get("title"):
        if search_mode == "exact":
            query = query.filter(Corpus.title == kwargs['title'])
        else:
            query = query.filter(Corpus.title.ilike(f"%{kwargs['title']}%"))
    
    if kwargs.get("author"):
        if search_mode == "exact":
            query = query.filter(Corpus.author == kwargs['author'])
        else:
            query = query.filter(Corpus.author.ilike(f"%{kwargs['author']}%"))
    
    if kwargs.get("source"):
        if search_mode == "exact":
            query = query.filter(Corpus.source == kwargs['source'])
        else:
            query = query.filter(Corpus.source.ilike(f"%{kwargs['source']}%"))
    
    if kwargs.get("category"):
        query = query.filter(Corpus.category == kwargs['category'])
    
    if kwargs.get("keywords"):
        # 关键词搜索使用模糊匹配
        query = query.filter(func.json_extract(Corpus.keywords, '$').like(f'%{kwargs["keywords"]}%'))
    
    if kwargs.get("language"):
        # 语言搜索使用模糊匹配
        from sqlalchemy import func
        query = query.filter(func.json_extract(Corpus.language_types, '$').like(f'%{kwargs["language"]}%'))
    
    if kwargs.get("medium"):
        query = query.filter(Corpus.medium == kwargs['medium'])
    
    if kwargs.get("region"):
        if search_mode == "exact":
            query = query.filter(Corpus.region == kwargs['region'])
        else:
            query = query.filter(Corpus.region.ilike(f"%{kwargs['region']}%"))
    
    if kwargs.get("date_from"):
        query = query.filter(Corpus.date >= kwargs['date_from'])
    
    if kwargs.get("date_to"):
        query = query.filter(Corpus.date <= kwargs['date_to'])
    
    if kwargs.get("tag"):
        query = query.join(Corpus.tags).filter(Tag.name == kwargs['tag'])
    
    # 分页
    skip = kwargs.get("skip", 0)
    limit = kwargs.get("limit", 10)
    
    return query.offset(skip).limit(limit).all()

# 获取语料统计信息
def get_corpus_statistics(db: Session):
    # 总语料数
    total = db.query(func.count(Corpus.id)).scalar()
    
    # 按分类统计
    categories = db.query(
        Corpus.category,
        func.count(Corpus.id)
    ).group_by(Corpus.category).all()
    
    # 按语言统计
    languages = db.query(
        CorpusContent.language,
        func.count(CorpusContent.id)
    ).group_by(CorpusContent.language).all()
    
    # 按媒介统计
    mediums = db.query(
        Corpus.medium,
        func.count(Corpus.id)
    ).group_by(Corpus.medium).all()
    
    return {
        "total": total,
        "categories": {cat: count for cat, count in categories if cat},
        "languages": {lang: count for lang, count in languages if lang},
        "mediums": {med: count for med, count in mediums if med}
    }
