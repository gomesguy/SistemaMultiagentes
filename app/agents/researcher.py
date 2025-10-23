from crewai import Agent
from app.tools.wikipedia_tool import WikipediaTool
from app.prompts import PROMPT_RESEARCHER
import json

class ResearcherAgent(Agent):
    def __init__(self, name="researcher"):
        super().__init__(name=name)
        self.wiki = WikipediaTool()

    async def run(self, topic: str):
        # 1) Buscar dados da Wikipedia
        extract = await self.wiki.fetch_extract(topic)
        if not extract:
            return {"summary": "", "bullets": [], "sources": []}
        
        # 2) Montar prompt para o LLM
        prompt = PROMPT_RESEARCHER.format(topic=topic) + "\n\nFonte (extract):\n" + extract[:8000]
        
        # 3) Chamada ao LLM (CrewAI usa llm_call internamente)
        try:
            llm_response = await self.llm_call(prompt)
        except Exception as e:
            print(f"Erro ao chamar LLM: {e}")
            llm_response = ""

        # 4) Tentar interpretar resposta como JSON
        try:
            parsed = json.loads(llm_response)
        except Exception:
            parsed = {
                "summary": extract[:2000],
                "bullets": [s.strip() for s in extract.split("\n") if s.strip()][:6],
                "sources": [f"https://pt.wikipedia.org/wiki/{topic}"]
            }

        return parsed

# ✅ Instância exportável (importável no crew_setup.py)
researcher_agent = ResearcherAgent()
