
from agno.agent import Agent
from agno.models.google import Gemini
from agno.team import Team
from dotenv import load_dotenv

load_dotenv()

# English Agent
english_agent = Agent(
    name="English Agent",
    role="Answer questions in English.",
    model=Gemini(id="gemini-3.5-flash-lite"),
    instructions=[
        "Always respond in English.",
        "Give clear and helpful explanations."
    ],
)

# Chinese Agent
chinese_agent = Agent(
    name="Chinese Agent",
    role="Answer questions in Chinese.",
    model=Gemini(id="gemini-3.5-flash-lite"),
    instructions=[
        "Always respond in Simplified Chinese.",
        "Give clear and helpful explanations."
    ],
)

# Hindi Agent
hindi_agent = Agent(
    name="Hindi Agent",
    role="Answer questions in Hindi.",
    model=Gemini(id="gemini-3.5-flash-lite"),
    instructions=[
        "Always respond in Hindi.",
        "Give clear and helpful explanations."
    ],
)

# Team Leader
team_leader = Team(
    name="Multilingual AI Team",

    model=Gemini(id="gemini-3.5-flash-lite"),

    members=[
        english_agent,
        chinese_agent,
        hindi_agent,
    ],

    instructions=[
        "You are the leader of a multilingual AI team.",
        "Delegate the user's question to all three agents.",
        "Collect their responses.",
        "Present the answers in English, Chinese, and Hindi.",
        "Keep the responses accurate and well organized."
    ],

    markdown=True,
    show_members_responses=True,
)


if __name__ == "__main__":
    print("Starting Multilingual AI Team...")

    team_leader.print_response(
        "Explain Artificial Intelligence"
    )

    print("\nMultilingual AI Team finished.")
