
import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

# 1. PAGE SETTINGS
st.set_page_config(
    page_title="Simple AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# 2.Load Data Set
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)

# 3. SIMPLE UI DESIGN
st.markdown(
    """
    <style>
    /* Page background */
    .stApp {
        background-color: #f5f7fb;
    }

    /* Main title */
    .title {
        text-align: center;
        font-size: 40px;
        font-weight: bold;
        color: #2563eb;
    }

    /* Subtitle */
    .subtitle {
        text-align: center;
        color: #64748b;
        font-size: 18px;
        margin-bottom: 30px;
    }

    /* Welcome box */
    .welcome {
        background-color: white;
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0px 4px 12px #d1d5db;
        margin-bottom: 25px;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #e0f2fe;
    }

    </style>
    """,
    unsafe_allow_html=True
)
# 4. TITLE
st.markdown(
    '<div class="title">🤖 AI Chatbot</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Ask questions and get intelligent answers</div>',
    unsafe_allow_html=True
)

# 5. SIDEBAR SETTINGS
st.sidebar.title("⚙️ Settings")
model = st.sidebar.selectbox(
    "Choose Model",
    [
        "llama-3.3-70b-versatile",
        "llama-3.1-8b-instant"
    ]
)
temperature = st.sidebar.slider(
    "Temperature",
    0.0,
    1.0,
    0.7
)
max_tokens = st.sidebar.slider(
    "Maximum Tokens",
    100,
    2048,
    1024
)

# 6. CHAT HISTORY
if "messages" not in st.session_state:
    st.session_state.messages = []

# 7. WELCOME MESSAGE
if len(st.session_state.messages) == 0:
    st.markdown(
        """
        <div class="welcome">

        <h2>👋 Welcome!</h2>

        <p>
        I am your AI assistant. Ask me anything about
        Python, AI, Machine Learning, or any other topic.
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

# 8. SHOW OLD MESSAGES
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])

# 9. USER MESSAGE
prompt = st.chat_input(
    "💬 Type your question here..."
)
if prompt:

    # Save user message

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Display user message

    with st.chat_message("user"):

        st.write(prompt)

    # Get AI response

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = client.chat.completions.create(

                model=model,

                messages=st.session_state.messages,

                temperature=temperature,

                max_tokens=max_tokens

            )

            answer = response.choices[0].message.content

            st.write(answer)

    # Save AI response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )
    
# 10. CLEAR CHAT BUTTON
if st.sidebar.button("🗑️ Clear Chat"):

    st.session_state.messages = []

    st.rerun()
