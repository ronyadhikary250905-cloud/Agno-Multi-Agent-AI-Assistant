
from agno.agent import Agent
from agno.models.google import Gemini
from agno.db.sqlite import SqliteDb
from dotenv import load_dotenv

load_dotenv()

# Create SQLite database
db = SqliteDb(db_file="agno.db")


def build_agent():
    return Agent(
        name="Memory Agent",

        model=Gemini(id="gemini-3.5-flash-lite"),

        db=db,

        markdown=True,

        instructions=[
            "You are an intelligent AI assistant with long-term memory.",
            "Remember useful information shared by the user.",
            "Use stored memories to personalize future responses.",
            "Answer questions using available conversation context.",
            "Never invent memories or personal information."
        ],

        add_history_to_context=True,
        num_history_runs=5,

        update_memory_on_run=True,
        add_memories_to_context=True,
    )


if __name__ == "__main__":
    print("Starting Memory Agent...")

    agent = build_agent()

    print("Memory Agent created successfully!")

    user_id = "demo-user-001"

    # First interaction: Save information
    agent.print_response(
        "My name is Rahul and I am a Data Analyst. "
        "I enjoy learning Python and Machine Learning.",
        user_id=user_id,
    )

    print("\n--- Testing Memory Recall ---\n")

    # Second interaction: Recall information
    agent.print_response(
        "What is my name, profession, and what do I enjoy learning?",
        user_id=user_id,
    )

    print("\nMemory Agent finished.")
