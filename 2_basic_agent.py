import os
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools

load_dotenv()

groq_model_id = os.getenv("GROQ_MODEL")

def get_stock_symbol(company_name:str)->str:
    """Use this function to get the symbol for a company.

    Args:
        company_name (str): The name of the company.

    Returns:
        str: The symbol for the company.
    """
    symbols = {
        "AtliQ" : "MSFT",
        "Tesla" : "TSLA",
        "Apple" : "AAPL",
        "Amazon" : "AMZN"
    }
    return symbols.get(company_name, company_name)

agent = Agent(
    name="Finance agent",
    model=Groq(id=groq_model_id),
    tools=[YFinanceTools(),get_stock_symbol],
    instructions=["Use tables to display data",
                  "Do not use get_stock_symbol if you can figure out stock symbol from a company name on your own. Use this function only when the company is not publically traded"],
    markdown=True
)

agent.print_response("What is the stock price of NVIDIA?")