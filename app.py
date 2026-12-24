"""
AI Chatbot using LLM APIs — by Sujen Purty
Streamlit chat app: model select, apni API key, streaming, chat history.
Bina API key ke DEMO (mock) mode chalega — clearly labelled.
"""
import os
import time

import streamlit as st

# .env file se key uthao (agar python-dotenv installed hai)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

st.set_page_config(page_title="AI Chatbot — LLM APIs", page_icon="🤖", layout="centered")

MODELS = {
    "OpenAI — gpt-4o-mini (sasta, fast)": ("openai", "gpt-4o-mini"),
    "OpenAI — gpt-4o (smart)": ("openai", "gpt-4o"),
    "Groq — llama-3.3-70b (fast, free tier)": ("groq", "llama-3.3-70b-versatile"),
    "Groq — llama-3.1-8b (sabse fast)": ("groq", "llama-3.1-8b-instant"),
    "Demo Mode — bina API key (mock jawab)": ("demo", "demo"),
}

# ---------------- Sidebar ----------------
with st.sidebar:
    st.title("🤖 AI Chatbot")
    st.caption("LLM APIs se bana chatbot — Sujen Purty")

    model_label = st.selectbox("Model select karo", list(MODELS.keys()))
    provider, model_name = MODELS[model_label]

    env_key_name = {"openai": "OPENAI_API_KEY", "groq": "GROQ_API_KEY"}.get(provider, "")
    env_key = os.getenv(env_key_name, "") if env_key_name else ""

    api_key = ""
    if provider != "demo":
        api_key = st.text_input(
            f"{provider.title()} API Key",
            value=env_key,
            type="password",
            help=".env file me key daal sakte ho, ya yahan paste karo. Key kahin save nahi hoti.",
        )
        if env_key:
            st.success(".env se key mil gayi ✅")
        elif not api_key:
            st.warning("API key nahi hai — Demo Mode select karo ya key daalo.")

    temperature = st.slider("Temperature (creativity)", 0.0, 1.0, 0.7, 0.1)
    system_prompt = st.text_area(
        "System Prompt",
        value="You are a helpful AI assistant. Answer clearly and simply.",
        height=80,
    )

    if st.button("🗑️ Chat Clear Karo", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption("**Kaise chalaye:** `streamlit run app.py`")
    st.caption("Key ke liye: OpenAI → platform.openai.com · Groq → console.groq.com (free tier)")

# ---------------- Chat state ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("💬 AI Chatbot using LLM APIs")
if provider == "demo":
    st.info("🟡 **DEMO MODE** — ye mock jawab hain, real AI nahi. Real jawab ke liye sidebar me model + API key select karo.")
elif not api_key:
    st.warning("⚠️ API key daalo sidebar me, warna jawab nahi aayega.")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


def demo_stream(user_text: str):
    """Mock streaming jawab — bina API key ke demo ke liye."""
    reply = (
        f"**[Demo Mode]** Tumne kaha: “{user_text}”\n\n"
        "Ye ek mock jawab hai taaki tum UI test kar sako. "
        "Real AI jawab ke liye sidebar me OpenAI ya Groq model select karo "
        "aur apni API key daalo (ya `.env` file me rakho)."
    )
    for word in reply.split(" "):
        yield word + " "
        time.sleep(0.03)


def llm_stream(provider: str, model: str, key: str, messages: list, temp: float):
    """OpenAI / Groq dono OpenAI-compatible SDK se streaming."""
    from openai import OpenAI

    base_url = "https://api.groq.com/openai/v1" if provider == "groq" else None
    client = OpenAI(api_key=key, base_url=base_url)
    stream = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temp,
        stream=True,
    )
    for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            yield delta


# ---------------- Chat input ----------------
if prompt := st.chat_input("Apna sawaal likho..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            if provider == "demo":
                answer = st.write_stream(demo_stream(prompt))
            elif not api_key:
                answer = "⚠️ Pehle sidebar me API key daalo, ya Demo Mode select karo."
                st.markdown(answer)
            else:
                api_messages = [{"role": "system", "content": system_prompt}] + [
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ]
                answer = st.write_stream(
                    llm_stream(provider, model_name, api_key, api_messages, temperature)
                )
        except Exception as e:  # galat key / network / quota — saaf batao
            answer = f"❌ Error aaya: `{e}`\n\nCheck karo: API key sahi hai? Internet chal raha hai? Quota bacha hai?"
            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
