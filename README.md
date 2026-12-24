# AI Chatbot using LLM APIs

A polished AI chatbot built with Streamlit and LLM APIs. It supports Groq and OpenAI models with streaming responses, chat history, and a clearly labelled Demo Mode that works without an API key.

**Live app:** https://ai-chatbot-using-llm-apis.streamlit.app/

**By:** Sujen Purty — Integrated M.Sc. Quantitative Economics & Data Science, BIT Mesra

## Features

- Premium dark, mobile-friendly chat interface
- Suggestion chips for quick questions
- Model selection: Groq GPT-OSS 120B / 20B, OpenAI GPT-4o-mini / GPT-4o
- Streaming responses with full conversation context
- API key via sidebar, `.env`, or Streamlit Cloud secrets
- Temperature control and editable system prompt
- New chat and chat download (.txt)
- Friendly error messages for invalid keys, unavailable models, and rate limits
- Demo Mode with mock responses when no API key is available

## Tech Stack

Python, Streamlit, OpenAI-compatible SDK, Groq API, OpenAI API

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open http://localhost:8501 in your browser.

## API Key

Create a free Groq API key at https://console.groq.com and paste it in the sidebar, or create a `.env` file:

```bash
GROQ_API_KEY=your_key_here
```

Never commit your real API key to GitHub.

## Project Structure

- `app.py` — Streamlit chatbot application
- `requirements.txt` — Python dependencies
- `.env.example` — example environment file

## App Preview

![AI Chatbot App Preview](app-preview.webp)

## How It Works

1. The user types a question or taps a suggestion chip.
2. The app sends the full conversation history to the selected LLM API (Groq or OpenAI) using the OpenAI-compatible SDK.
3. The model response streams back token by token and appears in real time.
4. Chat history is kept in the session, so follow-up questions have context.
5. Without an API key, Demo Mode shows clearly labelled mock responses for UI testing.

## Architecture

```
User (browser / mobile)
        |
Streamlit App (app.py)
        |
OpenAI-compatible SDK
        |
Groq API (GPT-OSS 120B / 20B)  or  OpenAI API (GPT-4o-mini / GPT-4o)
```

## Deployment

Deployed on Streamlit Community Cloud from this GitHub repository. The Groq API key is stored securely in Streamlit Cloud secrets, never in code.
