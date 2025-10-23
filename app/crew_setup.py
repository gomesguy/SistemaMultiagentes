from crewai import Crew
from app.agents.researcher import researcher_agent
from app.agents.writer import writer_agent
from app.tasks import research_task, writing_task  # se você ainda não criou, já te mostro como

def create_crew(llm_config=None):
    crew = Crew(
        name="article-crew",
        agents=[researcher_agent, writer_agent],
        tasks=[research_task, writing_task]
    )
    return crew
