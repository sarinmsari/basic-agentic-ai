from agno.agent import Agent
#from agno.models.openai import OpenAIChat
#from agno.models.google import Gemini
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools
from agno.tools.reasoning import ReasoningTools
import os

from dotenv import load_dotenv

load_dotenv()

groq_model_id = os.getenv("GROQ_MODEL")

agent = Agent(
    model=Groq(id=groq_model_id),
    tools=[
        ReasoningTools(add_instructions=True),
        YFinanceTools()
    ],
    instructions=[
        "Use tables to display data",
        "Only output the report, no other text",
        "IMPORTANT: When calling the 'think' tool, ensure the 'confidence' argument is a number (float), NOT a string.",
    ],
    markdown=True
)

agent.print_response(
    "Write a report on NVDA",
    stream=True,
    show_full_reasoning=True,
)