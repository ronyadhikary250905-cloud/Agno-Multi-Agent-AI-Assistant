# 🤖 Agno Multi-Agent AI Assistant

An intelligent **Multi-Agent AI Platform** built using Python, Agno Framework, Google Gemini API, and Streamlit.

This project demonstrates how multiple specialized AI agents can handle different tasks through a unified interface. Each agent is designed for a specific purpose, making the application modular, organized, and extensible.

Instead of relying on a single AI chatbot, this platform brings together multiple specialized agents to perform different tasks.

---

## ✨ Features

The platform includes five specialized AI agents:

### ✈️ 1. Travel Agent
- Provides travel-related information.
- Helps users explore travel destinations.
- Assists with travel planning and recommendations.

### 💰 2. Finance Agent
- Provides financial information and research assistance.
- Helps explore financial topics.
- Uses financial tools for data-driven insights.

### 🧠 3. Memory Agent
- Maintains user-specific conversational memory.
- Stores and retrieves relevant user context.
- Provides more personalized interactions.

### 👥 4. Team Agent
- Demonstrates multi-agent collaboration.
- Coordinates multiple agents to handle tasks.
- Combines specialized agent capabilities.

### ▶️ 5. YouTube Analyzer
- Helps analyze YouTube content.
- Extracts useful information from videos.
- Provides AI-powered content analysis.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Agno Framework | Building and managing AI agents |
| Google Gemini API | LLM integration |
| Streamlit | Interactive web application |
| DuckDuckGo Tools | Web search capabilities |
| YFinance Tools | Financial data access |
| SQLite | Local database and agent storage |

---

## 📚 Key Concepts Implemented

Through this project, I explored several important Agentic AI concepts:

- Agentic AI Architecture
- Multi-Agent Systems
- Specialized AI Agents
- Agent Collaboration
- Agent Memory Management
- LLM Integration
- Tool Calling and Tool Integration
- AI Workflow Coordination
- Streamlit Application Development
- Environment Variable Management

---

## 📂 Project Structure

```text
Agno-Multi-Agent-AI-Assistant/
│
├── .streamlit/
│   └── secrets.toml
│
├── agents/
│   ├── __init__.py
│   ├── travel.py
│   ├── finance.py
│   ├── memory.py
│   ├── team.py
│   └── youtube_analyzer.py
│
├── .env
├── .gitignore
├── agno.db
├── requirements.txt
├── ui.py
└── README.md
```

**Note:** Sensitive files such as `.env` and `secrets.toml`, along with local database files and virtual environments, should not be uploaded to GitHub.

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/ronyadhikary250905-cloud/Agno-Multi-Agent-AI-Assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd Agno-Multi-Agent-AI-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

You can obtain your API key from:

[Google AI Studio](https://aistudio.google.com/apikey)

Alternatively, configure Streamlit secrets in `.streamlit/secrets.toml`:

```toml
GOOGLE_API_KEY = "your_google_gemini_api_key"
```

**Important:** Never upload API keys or secret credentials to GitHub.

### 7. Run the Application

```bash
streamlit run ui.py
```

### 8. Open in Browser

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

---

## 🖥️ Application Interface

The application provides a unified Streamlit interface.

Users can:

- Select an AI agent from the sidebar.
- Interact with specialized agents.
- Ask questions through a chat interface.
- View previous messages during the session.
- Clear the conversation using the Clear Chat button.
- Provide a user ID when interacting with the Memory Agent.

---

## 🎯 Project Objectives

The primary objective of this project is to understand how Agentic AI systems work and how multiple specialized agents can be integrated into one application.

Through this project, I learned how to:

- Build specialized AI agents using Agno.
- Integrate Google Gemini models.
- Implement memory-enabled AI agents.
- Coordinate multiple agents.
- Integrate external tools into AI workflows.
- Build interactive AI applications using Streamlit.
- Organize an Agentic AI project using a modular architecture.

---

## 🚀 Future Enhancements

Some planned improvements include:

- 🔐 User authentication and authorization.
- 🧠 Advanced long-term memory.
- 🌐 More specialized AI agents.
- 🔄 Advanced multi-agent orchestration.
- 📄 PDF and document analysis agent.
- 🎙️ Voice-enabled AI assistant.
- ☁️ Cloud deployment.
- 📊 Agent performance monitoring.

---

## 👨‍💻 Developer

**Rony Adhikary**

Aspiring AI/ML Engineer | Full-Stack Developer

🔗 GitHub: [ronyadhikary250905-cloud](https://github.com/ronyadhikary250905-cloud)

---

## ⭐ Support

If you find this project interesting, consider giving the repository a ⭐ on GitHub!

**Built with Python, Agno, Google Gemini AI, and Streamlit.**

🚀 Exploring the future of Agentic AI, one agent at a time!
