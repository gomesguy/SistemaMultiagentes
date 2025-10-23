# models.py
from pydantic import BaseModel, Field
from typing import List

class ArticleOutput(BaseModel):
    topic: str = Field(..., description="Tópico solicitado")
    title: str
    content: str = Field(..., min_length=300, description="Conteúdo do artigo (mínimo 300 chars)")
    word_count: int
    sources: List[str]
