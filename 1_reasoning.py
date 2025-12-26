from agno.agent import Agent
#from agno.models.openai import OpenAIChat
#from agno.models.google import Gemini
from agno.models.groq import Groq
import os

from dotenv import load_dotenv

load_dotenv()

groq_model_id = os.getenv("GROQ_MODEL")

agent = Agent(
    model=Groq(id=groq_model_id),
    reasoning=True
)

agent.print_response(
    "How much time will it take cheetah to travel from New Delhi to Mumbai?",
    stream=True,
)