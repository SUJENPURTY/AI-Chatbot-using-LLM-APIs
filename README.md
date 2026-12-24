# 🤖 AI Chatbot using LLM APIs

Streamlit se bana simple AI chatbot. OpenAI aur Groq dono ke models chalte hain,
jawab **streaming** me aata hai (typewriter jaisa), aur bina API key ke
**Demo Mode** me mock jawab se UI test kar sakte ho.

**By:** Sujen Purty — Integrated M.Sc. Quantitative Economics & Data Science, BIT Mesra

## Features

- 💬 Chat UI (Streamlit `st.chat_message` + `st.chat_input`)
- 🎛️ Model select — OpenAI `gpt-4o-mini` / `gpt-4o`, Groq `openai/gpt-oss-120b` / `openai/gpt-oss-20b`
- 🔑 API key sidebar me paste karo **ya** `.env` file me rakho (key kahin save nahi hoti)
- ⚡ Streaming jawab
- 🧠 Chat history — pura conversation model ko context me jata hai
- 🗑️ Chat Clear button
- 🌡️ Temperature slider + System Prompt edit
- 🟡 Demo Mode — bina key ke mock jawab, clearly labelled

## Kaise Chalaye (Run Steps)

```bash
# 1. Folder me jao
cd ai-chatbot-llm

# 2. Packages install karo (sirf pehli baar)
pip install -r requirements.txt

# 3. (Optional) API key .env me rakho
cp .env.example .env
# .env kholo aur apni key daalo

# 4. App chalao
streamlit run app.py
```

Browser me `http://localhost:8501` khul jayega. Bas sawaal likho aur Enter dabao.

## API Key Kahan Se Milegi?

| Provider | Website | Note |
|---|---|---|
| Groq | console.groq.com | Free tier milta hai, shuruaat ke liye best |
| OpenAI | platform.openai.com | Paid, chhota balance add karna padta hai |

Key kabhi GitHub par mat daalo — `.env` file `.gitignore` me already hai.

## Tech Stack

Python · Streamlit · OpenAI SDK (Groq bhi isi SDK se, OpenAI-compatible API) · python-dotenv

## Kaise Kaam Karta Hai

1. User sawaal likhta hai → `st.session_state.messages` me save hota hai
2. System prompt + puri history model ko bheji jati hai
3. Model ka jawab chunk-by-chunk stream hota hai (`st.write_stream`)
4. Galat key / network error aaye to saaf error message dikhta hai

## Naya Proper App UI
Premium dark theme, mobile-friendly compact layout, suggestion chips,
chat download (.txt), friendly error messages (galat key / model / rate limit),
Streamlit Cloud secrets support (`GROQ_API_KEY`).
Live: https://ai-chatbot-using-llm-apis.streamlit.app/
