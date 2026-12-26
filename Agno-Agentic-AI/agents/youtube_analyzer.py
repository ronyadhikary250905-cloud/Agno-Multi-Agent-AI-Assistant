
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.youtube import YouTubeTools
from dotenv import load_dotenv

load_dotenv()


def build_agent():
    return Agent(
        name="YouTube Analyzer",

        model=Gemini(id="gemini-3.5-flash-lite"),

        tools=[
            YouTubeTools()
        ],

        markdown=True,

        instructions=[
                    "You are an expert multilingual YouTube video analyzer.",
                    "Analyze videos using their available transcripts.",
                    "Support transcripts in Hindi, English, and other languages.",
                    "Do not assume that transcripts must be in English.",
                    "If the transcript is in Hindi, understand it and provide the analysis in English unless requested otherwise.",
                    "Translate important Hindi concepts into English when useful.",
                    "Provide a detailed video summary.",
                    "Identify the main topics and important takeaways.",
                    "Explain difficult concepts in simple language.",
                    "Create useful study notes when requested.",
                    "Never invent video content.",
                    "If transcript retrieval fails, clearly explain why."
        ],

        add_datetime_to_context=True,
    )


if __name__ == "__main__":
    print("Starting YouTube Analyzer...")

    agent = build_agent()

    print("YouTube Analyzer created successfully!")

    video_url = input("\nEnter a YouTube video URL: ").strip()

    if video_url:
        agent.print_response(
            f"""
            Analyze this YouTube video: {video_url}

            Provide:
            1. Video summary
            2. Main topics
            3. Important key points
            4. Important concepts explained
            5. Final takeaways
            """
        )

    print("\nYouTube Analyzer finished.")
