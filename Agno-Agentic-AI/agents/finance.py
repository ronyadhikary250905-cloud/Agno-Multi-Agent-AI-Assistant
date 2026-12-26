
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.yfinance import YFinanceTools
from agno.tools.websearch import WebSearchTools
from dotenv import load_dotenv

load_dotenv()


def build_agent():
    return Agent(
        name="Finance Agent",

        model=Gemini(id="gemini-3.5-flash-lite"),

        tools=[
            YFinanceTools(),
            WebSearchTools(backend="google"),
        ],

        markdown=True,

        instructions=[
            "You are an expert financial research assistant.",
            "Use Yahoo Finance tools to retrieve stock information.",
            "Use web search to find recent financial news.",
            "Explain financial concepts in simple language.",
            "Clearly distinguish facts from opinions.",
            "Never guarantee investment returns.",
            "Mention the date of financial information when available."
        ],

        add_datetime_to_context=True,
    )


if __name__ == "__main__":
    print("Starting Finance Agent...")

    agent = build_agent()

    print("Finance Agent created successfully!")

    agent.print_response(
        "Analyze Microsoft (MSFT). Show its stock price, "
        "company information, and analyst recommendations."
    )

    print("Finance Agent finished.")

