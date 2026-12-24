"""
AI Chatbot using LLM APIs — by Sujen Purty
Polished Streamlit chat app: premium dark UI, mobile friendly,
model select (Groq GPT-OSS + OpenAI), streaming, history, download.
Bina API key ke DEMO (mock) mode — clearly labelled.
"""
import os
import time
from datetime import datetime

import streamlit as st

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

st.set_page_config(
    page_title="AI Chatbot — LLM APIs",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ---------------- Premium dark UI (mobile compact) ----------------
st.markdown(
    """
    <style>
    .stApp { background: #0a0a0f; color: #f2f2f7; }
    .block-container { max-width: 760px; padding: 1rem 1rem 6rem; }
    header[data-testid="stHeader"] { background: transparent; }
    #MainMenu, footer { visibility: hidden; }

    .hero { text-align: center; padding: 1.2rem 0 .4rem; }
    .hero .logo {
        width: 56px; height: 56px; margin: 0 auto .6rem; border-radius: 16px;
        background: linear-gradient(135deg,#6d5cff,#00c2ff);
        display:flex; align-items:center; justify-content:center; font-size:28px;
        box-shadow: 0 8px 28px rgba(109,92,255,.45);
    }
    .hero h1 { font-size: 1.55rem; margin: 0; letter-spacing:-.02em; }
    .hero p { color:#9a9ab0; font-size:.88rem; margin:.3rem 0 0; }
    .badge {
        display:inline-block; margin-top:.55rem; padding:.18rem .6rem; border-radius:999px;
        background:rgba(109,92,255,.16); color:#b9b0ff; font-size:.72rem; font-weight:600;
        border:1px solid rgba(109,92,255,.35);
    }

    /* chat bubbles */
    [data-testid="stChatMessage"] {
        background:#14141d; border:1px solid #23232f; border-radius:16px;
        padding:.65rem .85rem; margin-bottom:.55rem;
    }
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
        background:linear-gradient(135deg,#2b2bff,#6d5cff); border:none; margin-left:12%;
    }
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
        margin-right:6%;
    }
    [data-testid="stChatMessage"] p { font-size:.95rem; line-height:1.55; }

    /* suggestion chips */
    .stButton > button {
        background:#171722; color:#e8e8f2; border:1px solid #2a2a3a; border-radius:999px;
        padding:.42rem .8rem; font-size:.82rem; width:100%;
        transition: all .15s ease;
    }
    .stButton > button:hover { border-color:#6d5cff; color:#fff; background:#1e1e2e; }

    /* chat input pill */
    [data-testid="stChatInput"] {
        background:#14141d; border:1px solid #2a2a3a; border-radius:999px;
    }
    [data-testid="stChatInput"] textarea { font-size:.95rem; }

    section[data-testid="stSidebar"] { background:#101018; }
    .stSelectbox label, .stTextInput label, .stSlider label, .stTextArea label {
        font-size:.8rem; color:#b9b9cc;
    }
    @media (max-width: 640px) {
        .block-container { padding:.6rem .7rem 6rem; }
        .hero h1 { font-size:1.3rem; }
        [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) { margin-left:6%; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

MODELS = {
    "Groq — GPT-OSS 120B (fast, free)": ("groq", "openai/gpt-oss-120b"),
    "Groq — GPT-OSS 20B (sabse fast)": ("groq", "openai/gpt-oss-20b"),
    "OpenAI — gpt-4o-mini (sasta)": ("openai", "gpt-4o-mini"),
    "OpenAI — gpt-4o (smart)": ("openai", "gpt-4o"),
    "Demo Mode — bina API key": ("demo", "demo"),
}

SUGGESTIONS = [
    "Python me list aur tuple ka farak samjhao",
    "Machine Learning kya hai, simple bhasha me",
    "Ek chhota sa motivational quote do",
    "SQL me JOIN ka example do",
]

if "messages" not in st.session_state:
    st.session_state.messages = []
if "pending" not in st.session_state:
    st.session_state.pending = None

# ---------------- Sidebar ----------------
with st.sidebar:
    st.markdown("### 🤖 AI Chatbot")
    st.caption("LLM APIs se bana · Sujen Purty")

    model_label = st.selectbox("Model", list(MODELS.keys()))
    provider, model_name = MODELS[model_label]

    env_key_name = {"openai": "OPENAI_API_KEY", "groq": "GROQ_API_KEY"}.get(provider, "")
    env_key = os.getenv(env_key_name, "") if env_key_name else ""
    # Streamlit Cloud secrets bhi check karo
    if not env_key and env_key_name:
        try:
            env_key = st.secrets.get(env_key_name, "")
        except Exception:
            env_key = ""

    api_key = ""
    if provider != "demo":
        api_key = st.text_input(
            f"{provider.title()} API Key", value=env_key, type="password",
            help="Key kahin save nahi hoti. Groq free key: console.groq.com",
        )
        if env_key:
            st.success("Key mil gayi ✅")
        elif not api_key:
            st.warning("Key daalo ya Demo Mode chuno.")

    temperature = st.slider("Creativity (temperature)", 0.0, 1.0, 0.7, 0.1)
    system_prompt = st.text_area(
        "System Prompt",
        value="You are a helpful AI assistant. Answer clearly and simply. "
              "If the user writes in Hinglish, reply in Hinglish.",
        height=80,
    )

    st.divider()
    if st.button("🗑️ Nayi Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    if st.session_state.messages:
        chat_text = "\n\n".join(
            f"{'You' if m['role']=='user' else 'AI'}: {m['content']}"
            for m in st.session_state.messages
        )
        st.download_button(
            "⬇️ Chat Download", chat_text,
            file_name=f"chat-{datetime.now():%Y%m%d-%H%M}.txt",
            mime="text/plain", use_container_width=True,
        )

    st.caption(f"Messages: {len(st.session_state.messages)}")
    st.caption("Groq free key → console.groq.com")

# ---------------- Header ----------------
st.markdown(
    """
    <div class="hero">
      <div class="logo">🤖</div>
      <h1>AI Chatbot</h1>
      <p>Kuch bhi pucho — jawab streaming me milega</p>
      <span class="badge">LLM APIs · by Sujen Purty</span>
    </div>
    """,
    unsafe_allow_html=True,
)

if provider == "demo":
    st.info("🟡 **Demo Mode** — mock jawab hai. Real AI ke liye sidebar me Groq model chuno.")
elif not api_key:
    st.warning("⚠️ Sidebar me API key daalo, warna jawab nahi aayega.")

# ---------------- Suggestions (sirf khaali chat par) ----------------
if not st.session_state.messages:
    cols = st.columns(2)
    for i, s in enumerate(SUGGESTIONS):
        if cols[i % 2].button(s, key=f"sug{i}"):
            st.session_state.pending = s
            st.rerun()

for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="🧑" if msg["role"] == "user" else "🤖"):
        st.markdown(msg["content"])


def demo_stream(user_text: str):
    reply = (
        f"**[Demo Mode]** Tumne kaha: “{user_text}”\n\n"
        "Ye mock jawab hai UI test ke liye. Real jawab ke liye sidebar me "
        "Groq model select karo aur free API key daalo (console.groq.com)."
    )
    for word in reply.split(" "):
        yield word + " "
        time.sleep(0.03)


def llm_stream(provider_: str, model: str, key: str, messages: list, temp: float):
    from openai import OpenAI

    base_url = "https://api.groq.com/openai/v1" if provider_ == "groq" else None
    client = OpenAI(api_key=key, base_url=base_url)
    stream = client.chat.completions.create(
        model=model, messages=messages, temperature=temp, stream=True,
    )
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content


def friendly_error(e: Exception) -> str:
    msg = str(e)
    if "401" in msg or "Invalid API Key" in msg:
        return "❌ API key galat hai. Sidebar me sahi key daalo, ya Groq par nayi key banao."
    if "404" in msg or "does not exist" in msg:
        return "❌ Ye model is account par available nahi hai. Dusra model select karo."
    if "429" in msg or "rate" in msg.lower():
        return "⏳ Rate limit ho gaya. Thodi der baad phir try karo."
    return f"❌ Error aaya: `{msg}`\n\nKey, internet aur quota check karo."


prompt = st.chat_input("Apna sawaal likho...") or st.session_state.pop("pending", None)

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🧑"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="🤖"):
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
                with st.spinner("Soch raha hai..."):
                    answer = st.write_stream(
                        llm_stream(provider, model_name, api_key, api_messages, temperature)
                    )
                if not answer:
                    answer = "Koi jawab nahi aaya, phir se try karo."
                    st.markdown(answer)
        except Exception as e:
            answer = friendly_error(e)
            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
