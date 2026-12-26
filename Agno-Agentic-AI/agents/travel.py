
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.websearch import WebSearchTools
from dotenv import load_dotenv

load_dotenv()

print("Starting Travel Agent...")


def build_agent():

    return Agent(
        name="Travel Agent",

        model=Gemini(
            id="gemini-3.5-flash-lite"
        ),

        tools=[
            WebSearchTools(backend="google")
        ],

        markdown=True,

        instructions=[
            "You are a helpful and expert travel agent.",
            "Search for current travel information.",
            "Check official government travel advisories.",
            "Never invent information."
        ],

        add_datetime_to_context=True
    )


if __name__ == "__main__":

    print("Building agent...")

    agent = build_agent()

    print("Agent created successfully!")

    agent.print_response(
        "Hello! Introduce yourself as a travel agent."
    )

    print("Travel Agent finished.")

