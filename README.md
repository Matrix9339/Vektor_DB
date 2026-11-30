# VektorDB — Conversational AI Chatbot with LangGraph & Streamlit

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://vektordb.streamlit.app/)

**Live App:** [https://vektordb.streamlit.app/](https://vektordb.streamlit.app/)

A full-stack conversational AI web application built with **LangGraph**, **Streamlit**, and **Cloudflare Workers AI**, featuring persistent multi-session chat history powered by **SQLite**.

---

## Features

- **Live Hosted Interface:** Accessible directly in the browser at [vektordb.streamlit.app](https://vektordb.streamlit.app/).
- **Persistent Multi-Thread Memory:** Uses LangGraph's `SqliteSaver` checkpointer (`chatbot.db`) to save and restore conversation states across page reloads and sessions.
- **Session & Thread Management:** Create new conversations on demand or switch between previous `thread_id` sessions from the Streamlit sidebar.
- **Serverless LLM Inference:** Connects to Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fp8-fast`) via `langchain-openai`'s OpenAI-compatible client.
- **Environment-Aware Secret Management:** Reads credentials from a local `.env` file during development and automatically falls back to `st.secrets` in production on Streamlit Community Cloud.

---

## Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Frontend UI & Hosting** | Streamlit ([vektordb.streamlit.app](https://vektordb.streamlit.app/)) |
| **Agent Orchestration** | LangGraph (`StateGraph`, `add_messages`) |
| **LLM Integration** | LangChain (`langchain-openai`, `langchain-core`) |
| **Model Provider** | Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fp8-fast`) |
| **State Persistence** | SQLite (`langgraph-checkpoint-sqlite`) |
| **Configuration** | `python-dotenv`, Streamlit Cloud Secrets |

---

## Project Structure

```text
├── app.py               # Streamlit frontend, chat UI, and sidebar thread navigation
├── backend.py           # LangGraph state graph, Cloudflare LLM client, and SQLite checkpointer
├── requirements.txt     # Python dependencies for local and cloud environments
├── .gitignore           # Excludes .env, local SQLite databases, and cache files from Git
├── .env                 # Local environment variables (not tracked in Git)
└── chatbot.db           # Auto-generated SQLite checkpoint database (not tracked in Git)
```

---

## Local Setup

### 1. Clone the Repository

```bash
git clone [https://github.com/matrix9339/vektordb.git](https://github.com/matrix9339/vektordb.git)
cd vektordb
```

### 2. Create an Environment & Install Dependencies

```bash
conda create -n chatbot-env python=3.11 -y
conda activate chatbot-env
python -m pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root directory and add your Cloudflare Workers AI credentials:

```env
ACCOUNT_ID=your_32_character_cloudflare_account_id
API_TOKEN=your_cloudflare_api_token
```

### 4. Run the Application

```bash
streamlit run app.py
```

The app will launch locally at `http://localhost:8501`.

---

## Deployment

This project is deployed on **Streamlit Community Cloud** at [https://vektordb.streamlit.app/](https://vektordb.streamlit.app/):

1. Push `app.py`, `backend.py`, `requirements.txt`, and `.gitignore` to GitHub (keeping `.env` and `*.db` excluded).
2. Connect the repository on [share.streamlit.io](https://share.streamlit.io) with `app.py` as the entry point.
3. Configure credentials under **Settings → Secrets** in TOML format:

```toml
ACCOUNT_ID = "your_32_character_cloudflare_account_id"
API_TOKEN = "your_cloudflare_api_token"
```

---

## Author

**Himanshu Singh**  
- Live App: [vektordb.streamlit.app](https://vektordb.streamlit.app/)  
- GitHub: [@matrix9339](https://github.com/matrix9339)  
- Portfolio: [matrix9339.github.io/Portfolio](https://matrix9339.github.io/Portfolio)