
import streamlit as st
import os

from dotenv import load_dotenv

from agents.travel import build_agent as build_travel_agent
from agents.finance import build_agent as build_finance_agent
from agents.memory import build_agent as build_memory_agent
from agents.youtube_analyzer import build_agent as build_youtube_agent

from agents.team import team_leader

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Agentic AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# API key
if not os.getenv("GOOGLE_API_KEY"):
    try:
        os.environ["GOOGLE_API_KEY"] = st.secrets["GOOGLE_API_KEY"]
    except Exception:
        st.error("Google API key not found. Check your .env file.")
        st.stop()


# Initialize agents
@st.cache_resource
def load_agents():
    return {
        "Travel Agent": build_travel_agent(),
        "Finance Agent": build_finance_agent(),
        "Memory Agent": build_memory_agent(),
        "Team Agent": team_leader,
        "YouTube Analyzer": build_youtube_agent(),
    }


agents = load_agents()


# Application title
st.title("🤖 Agentic AI Assistant")

st.markdown(
    "### Your Multi-Agent AI Platform\n"
    "Interact with specialized AI agents for different tasks."
)

st.divider()


# Sidebar
st.sidebar.title("Agent Selection")

selected_agent = st.sidebar.selectbox(
    "Choose an AI Agent",
    list(agents.keys())
)

user_id = "demo-user-001"

if selected_agent == "Memory Agent":
    user_id = st.sidebar.text_input(
        "Memory User ID",
        value="demo-user-001"
    )


if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()


# Selected agent
agent = agents[selected_agent]

st.subheader(f"💬 {selected_agent}")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
if prompt := st.chat_input("Ask your agent anything..."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Agent is thinking..."):

            try:
                if selected_agent == "Memory Agent":
                    response = agent.run(
                        prompt,
                        user_id=user_id
                    )
                else:
                    response = agent.run(prompt)

                answer = response.content

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Agent error: {e}")
