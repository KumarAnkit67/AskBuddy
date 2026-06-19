# AskBuddy
AI assistant with memory &amp; search
# AskBuddy

AI Agent built using:

- LangGraph
- Groq
- Tavily
- Streamlit

## Installation

```bash
git clone <repo-url>

cd askbuddy

python -m venv .venv

source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Add API Keys:

```env
GROQ_API_KEY=xxxx
TAVILY_API_KEY=xxxx
```

Run:

```bash
streamlit run app/main.py
```

Features:

- Tool Calling
- Web Search
- Calculator
- Memory
- Streamlit Chat UI
- LangGraph Agent Loop