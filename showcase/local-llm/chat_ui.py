"""Gemma's own chat window. Run: streamlit run chat_ui.py

Written by Gemma 4 E4B on a home PC. This copy has fixes and tidying by Claude: the notes
marked FIX say what was wrong. The version on that PC has only Gemma's own code.
"""
import requests
import streamlit as st

# --- Configuration ---
OLLAMA_API_URL = "http://localhost:11434/api/chat"  # FIX 1: was /api/generate, which expects a single prompt
MODELS = ["gemma4:e4b", "gemma4:e2b"]  # only list models you have: run "ollama list"
NUM_CTX = 16384  # context window in tokens. Lower it if you run out of memory.
# FIX 3: without the first sentence, Gemma believed it ran in a data center.
SYSTEM_PROMPT = "You run locally on the user's own computer through Ollama. You are a helpful, highly intelligent, and witty conversational AI assistant. Keep your responses concise and engaging."

# Profile pictures. Use any emoji, or the path of an image file such as "me.png".
AVATARS = {"user": "🧑‍💻", "assistant": "🦙"}

# --- Custom CSS for Aesthetics ---
CSS = """
<style>
    /* Global body styling */
    .stApp {
        background-color: #1e1e2f; /* Dark background */
        color: #e0e0ff; /* Light text */
    }
    /* Streamlit chat message styling */
    div[data-testid="stChatMessage"] {
        background-color: #2c2c42 !important;
        border-radius: 15px;
        padding: 10px;
        margin-bottom: 15px;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
    }
    /* Specific styling for user/assistant roles */
    div[data-testid="stChatMessage"] > div:first-child {
        font-weight: bold;
        margin-bottom: 5px;
        color: #89b4fa; /* Blue for assistant */
    }
    /* Customizing the input area */
    .stChatInput {
        background-color: #1e1e2f !important;
        border: 1px solid #4c4c6d;
        border-radius: 25px;
        padding: 10px;
    }
    /* Header styling */
    .main-title {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        color: #a6e3a1; /* Green accent */
        text-shadow: 0 0 5px rgba(166, 227, 161, 0.5);
    }
</style>
"""

# --- Streamlit Page Setup ---
st.set_page_config(page_title="✨ Ollama AI Agent", page_icon="✨", layout="centered")
st.markdown(CSS, unsafe_allow_html=True)

# --- Sidebar Setup (Configuration and Info) ---
with st.sidebar:
    st.title("⚙️ Configuration")
    st.markdown("---")

    st.subheader("Model Selection")
    st.session_state.MODEL_NAME = st.selectbox(
        "Select your Ollama model:", MODELS, index=0)

    st.subheader("Parameters")
    st.session_state.TEMPERATURE = st.slider("Creativity (Temperature)", 0.0, 1.0, 0.8, 0.1)

    st.markdown("---")
    st.info(f"**System Prompt:** {SYSTEM_PROMPT}")
    st.caption("Local deployment via Ollama.")

# --- Initialization ---
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I'm your Conversational Agent. Ask me anything, and I'll respond using the power of Ollama."}
    ]


# --- Core Chat Function ---
# FIX 2: the @st.cache_data line that was here is gone. It remembered failed answers too.
def get_ollama_response(history, temperature):
    """Send the whole conversation to Ollama and return the reply."""
    messages_payload = [{"role": "system", "content": SYSTEM_PROMPT}]
    for msg in history:
        messages_payload.append({"role": msg["role"], "content": msg["content"]})

    data = {
        "model": st.session_state.MODEL_NAME,
        "messages": messages_payload,
        "stream": False,
        "options": {"temperature": temperature, "num_ctx": NUM_CTX},
    }

    try:
        response = requests.post(OLLAMA_API_URL, json=data)
        response.raise_for_status()
        return response.json()["message"]["content"]
    except requests.exceptions.ConnectionError:
        st.error("🔴 Connection Error: Could not reach Ollama. Please ensure Ollama is running locally on port 11434.")
        return None
    except Exception as e:
        st.error(f"An unexpected API error occurred: {e}")
        return None


# --- Display Chat History ---
st.title("🧠 Conversational Agent")
st.caption(f"Powered by {st.session_state.MODEL_NAME} running locally.")

for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar=AVATARS[message["role"]]):
        st.markdown(message["content"])

# --- Main Input Loop ---
if prompt := st.chat_input("Type your message here..."):
    # 1. Display user message immediately and save it
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar=AVATARS["user"]):
        st.markdown(prompt)

    # 2. Generate AI response
    with st.chat_message("assistant", avatar=AVATARS["assistant"]):
        with st.spinner(f"✨ Thinking via {st.session_state.MODEL_NAME}..."):
            response = get_ollama_response(st.session_state.messages, st.session_state.TEMPERATURE)
        if response:
            st.markdown(response)
            # 3. Save AI response to history
            st.session_state.messages.append({"role": "assistant", "content": response})
