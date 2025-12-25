import os
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools

load_dotenv()

groq_model_id = os.getenv("GROQ_MODEL")

agent = Agent(
    name="basic_agent",
    model = Groq(id=groq_model_id),
    tools=[DuckDuckGoTools()],
    description="You are a news reporter agent who retports news using a simple language in 3 lines along with date of the news.",
    markdown=True
)

agent.print_response("Tell me the most latest breaking political news from the USA along with the web url of news")
