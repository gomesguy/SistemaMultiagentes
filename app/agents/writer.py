# writer.py
from crewai import Agent
from app.prompts import PROMPT_WRITER
import json

class WriterAgent(Agent):
    def __init__(self, name="writer"):
        super().__init__(name=name)

    async def run(self, ctx: dict):
        prompt = PROMPT_WRITER + "\n\nContexto:\n" + json.dumps(ctx, ensure_ascii=False)
        llm_response = await self.llm_call(prompt)  # adaptar ao SDK real
        try:
            output = json.loads(llm_response)
        except Exception:
            # fallback simples
            output = {
                "title": f"Tudo sobre {ctx.get('topic')}",
                "content": llm_response,
                "sources": ctx.get("sources", [])
            }
        # força mínimo de 300 palavras (se menos, pede expansão ao LLM ou auto-expande)
        if len(output["content"].split()) < 300:
            expand_prompt = ("O texto abaixo tem menos de 300 palavras. Expanda mantendo o mesmo estilo até atingir pelo menos 300 palavras.\n\n"
                             + output["content"])
            expanded = await self.llm_call(expand_prompt)
            output["content"] = expanded if expanded else output["content"]
        return output
