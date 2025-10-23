# main.py
import os
import asyncio
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.crew_setup import create_crew
from app.models import ArticleOutput

app = FastAPI(title="CrewAI Wiki Article Generator")

# criar crew (padrão usa variáveis de ambiente para LLM)
crew = create_crew(llm_config=None)

class GenerateRequest(BaseModel):
    topic: str

@app.post("/generate", response_model=ArticleOutput)
async def generate(req: GenerateRequest):
    topic = req.topic.strip()
    if not topic:
        raise HTTPException(status_code=400, detail="Topic obrigatório")
    # 1) pesquisar
    researcher = crew.get_agent("researcher")
    research_result = await researcher.run(topic=topic)
    # 2) escrever
    writer = crew.get_agent("writer")
    ctx = {"topic": topic, **research_result}
    article = await writer.run(ctx)
    word_count = len(article["content"].split())
    output = ArticleOutput(
        topic=topic,
        title=article["title"],
        content=article["content"],
        word_count=word_count,
        sources=article.get("sources", research_result.get("sources", []))
    )
    # validação automática do Pydantic (min_length está no modelo)
    return output
