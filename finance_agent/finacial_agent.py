from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.duckduckgo import DuckDuckGo
from phi.tools.yfinance import YFinanceTools
from dotenv import load_dotenv
import openai

import os
load_dotenv()


openai.api_key = os.getenv("OPENAI_API_KEY")
# web search search agent
web_search_agent = Agent(
    name= "web search  AI agent",
    role="Search for web information",
    model= Groq(id="llama3-groq-70b-8192-tool-use-preview"),
    tools = [DuckDuckGo()],
    instructions=["Always include sources"],
    show_tool_calls=True,
    markdown=True
)

# financial agent
yfinance_agent = Agent(
    name="finance  AI agent",
    model=Groq(id="llama3-groq-70b-8192-tool-use-preview"),
    tools=[YFinanceTools(stock_price= True, analyst_recommendations=True, stock_fundamentals=True)],
    instructions=["use table to display the data"],
    show_tool_calls=True,
    markdown=True
)

# orchestration agent
multi_ai_agent = Agent(
    team=[web_search_agent, yfinance_agent],
    instructions=["Always include sources","use table to display the data"],
    show_tool_calls=True,
    markdown=True
)

multi_ai_agent.print_response("Summerise analyst recommendation and share the latest news for NVDA", stream=True)