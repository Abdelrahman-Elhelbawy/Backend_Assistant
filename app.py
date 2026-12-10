import uuid

import streamlit as st

from chatbot import chatbot


CUSTOM_CSS = """
<style>
:root {
    --bg-canvas: #142128;
    --bg-sidebar: #0e181d;
    --bg-surface: #192a33;
    --bg-code: #0b1317;
    --blue-deep: #064b76;
    --blue-accent: #2e83b9;
    --ice-blue: #bce2fa;
    --text-primary: #f0f8ff;
    --text-secondary: #9ecce8;
}

/* Global Canvas */
html, body, .stApp, [data-testid="stAppViewContainer"] {
    background-color: var(--bg-canvas) !important;
    color: var(--text-primary) !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
}

[data-testid="stHeader"] {
    background: rgba(20, 33, 40, 0.9) !important;
    backdrop-filter: blur(8px);
}

/* Sidebar (ChatGPT-style) */
[data-testid="stSidebar"] {
    background-color: var(--bg-sidebar) !important;
    border-right: 1px solid rgba(6, 75, 118, 0.55) !important;
}

[data-testid="stSidebar"] * {
    color: var(--text-primary);
}

.sidebar-brand {
    font-size: 0.95rem;
    font-weight: 700;
    color: var(--ice-blue) !important;
    letter-spacing: -0.01em;
    margin-bottom: 12px;
    padding: 4px 2px;
}

.sidebar-section-label {
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--text-secondary) !important;
    margin: 20px 0 8px 2px;
    opacity: 0.85;
}

.sidebar-info-card {
    background: rgba(25, 42, 51, 0.7);
    border: 1px solid rgba(6, 75, 118, 0.65);
    border-radius: 12px;
    padding: 12px 14px;
    font-size: 0.82rem;
    line-height: 1.5;
    color: var(--text-secondary) !important;
}

/* Main Centered Column */
.block-container {
    max-width: 780px !important;
    padding-top: 2rem !important;
    padding-bottom: 6rem !important;
}

/* Welcome Hero (Empty State) */
.welcome-hero {
    text-align: center;
    padding: 3.5rem 1rem 1.8rem;
}

.welcome-logo {
    width: 48px;
    height: 48px;
    margin: 0 auto 14px;
    border-radius: 14px;
    background: linear-gradient(135deg, var(--blue-deep) 0%, var(--blue-accent) 100%);
    border: 1px solid rgba(188, 226, 250, 0.35);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.25rem;
    font-weight: 700;
    color: #ffffff;
    box-shadow: 0 8px 24px rgba(6, 75, 118, 0.45);
}

.welcome-title {
    margin: 0 0 8px 0;
    font-size: 1.65rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: var(--text-primary);
}

.welcome-subtitle {
    margin: 0 auto;
    max-width: 540px;
    font-size: 0.94rem;
    line-height: 1.55;
    color: var(--text-secondary);
}

/* Suggestion Cards & Sidebar Buttons */
.stButton > button {
    background-color: var(--bg-surface) !important;
    color: var(--text-primary) !important;
    border: 1px solid rgba(6, 75, 118, 0.85) !important;
    border-radius: 14px !important;
    padding: 12px 16px !important;
    font-size: 0.88rem !important;
    font-weight: 500 !important;
    line-height: 1.4 !important;
    text-align: left !important;
    justify-content: flex-start !important;
    transition: background-color 0.16s ease, border-color 0.16s ease, transform 0.16s ease !important;
}

.stButton > button:hover {
    background-color: rgba(6, 75, 118, 0.55) !important;
    border-color: var(--blue-accent) !important;
    color: #ffffff !important;
    transform: translateY(-1px);
}

[data-testid="stSidebar"] .stButton > button {
    background-color: rgba(6, 75, 118, 0.35) !important;
    border: 1px solid rgba(46, 131, 185, 0.45) !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    color: var(--ice-blue) !important;
    justify-content: center !important;
    text-align: center !important;
}

[data-testid="stSidebar"] .stButton > button:hover {
    background-color: var(--blue-deep) !important;
    border-color: var(--blue-accent) !important;
    color: #ffffff !important;
}

/* Chat Messages (ChatGPT Style) */
[data-testid="stChatMessage"] {
    background-color: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 10px 0 !important;
    margin-bottom: 6px !important;
}

/* User Message: Right-aligned compact bubble */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
    flex-direction: row-reverse !important;
    background-color: var(--blue-deep) !important;
    border: 1px solid rgba(46, 131, 185, 0.55) !important;
    border-radius: 18px 18px 4px 18px !important;
    padding: 12px 16px !important;
    margin-left: auto !important;
    max-width: 78% !important;
    width: fit-content !important;
    margin-bottom: 14px !important;
}

[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageAvatarUser"] {
    display: none !important;
}

[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) p {
    color: #ffffff !important;
    margin: 0 !important;
}

/* Assistant Message: Clean full-width prose */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
    background-color: transparent !important;
    padding: 8px 4px 18px !important;
    border-bottom: 1px solid rgba(6, 75, 118, 0.28) !important;
    border-radius: 0 !important;
}

[data-testid="stChatMessageAvatarAssistant"] {
    background: linear-gradient(135deg, var(--blue-deep) 0%, var(--blue-accent) 100%) !important;
    color: #ffffff !important;
    border: 1px solid rgba(188, 226, 250, 0.3) !important;
}

/* High-Contrast Markdown Typography */
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] td,
[data-testid="stChatMessage"] th,
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: var(--text-primary) !important;
    line-height: 1.65 !important;
    font-size: 0.96rem !important;
}

[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] h4,
[data-testid="stChatMessage"] strong {
    color: var(--ice-blue) !important;
}

[data-testid="stChatMessage"] a {
    color: #6bc2f5 !important;
    text-decoration: underline;
}

/* Code Blocks */
[data-testid="stChatMessage"] code {
    background-color: rgba(6, 75, 118, 0.55) !important;
    color: var(--ice-blue) !important;
    border: 1px solid rgba(46, 131, 185, 0.35) !important;
    border-radius: 5px !important;
    padding: 1px 6px !important;
    font-size: 0.87em !important;
}

[data-testid="stChatMessage"] pre {
    background-color: var(--bg-code) !important;
    border: 1px solid rgba(6, 75, 118, 0.8) !important;
    border-radius: 12px !important;
    padding: 14px 16px !important;
    margin: 10px 0 !important;
}

[data-testid="stChatMessage"] pre code {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
    color: var(--text-primary) !important;
}

/* Floating Pill Chat Input */
[data-testid="stBottom"],
[data-testid="stBottomBlockContainer"],
[data-testid="stBottom"] > div {
    background: linear-gradient(180deg, rgba(20, 33, 40, 0) 0%, #142128 28%) !important;
    border-top: none !important;
}

[data-testid="stChatInput"] {
    max-width: 780px !important;
    margin: 0 auto !important;
}

[data-testid="stChatInput"] > div {
    background-color: var(--bg-surface) !important;
    border: 1px solid rgba(46, 131, 185, 0.45) !important;
    border-radius: 26px !important;
    padding: 4px 8px 4px 14px !important;
    box-shadow: 0 8px 28px rgba(0, 0, 0, 0.32) !important;
}

[data-testid="stChatInput"] > div:focus-within {
    border-color: var(--blue-accent) !important;
    box-shadow: 0 0 0 2px rgba(46, 131, 185, 0.3), 0 8px 28px rgba(0, 0, 0, 0.35) !important;
}

[data-testid="stChatInput"] textarea {
    color: var(--text-primary) !important;
    caret-color: var(--ice-blue) !important;
    font-size: 0.95rem !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: var(--text-secondary) !important;
    opacity: 0.78 !important;
}

[data-testid="stChatInputSubmitButton"] {
    background-color: var(--blue-accent) !important;
    color: #ffffff !important;
    border-radius: 50% !important;
    width: 34px !important;
    height: 34px !important;
}

[data-testid="stChatInputSubmitButton"]:hover {
    background-color: #3795d1 !important;
}
</style>
"""

WELCOME_HTML = """
<div class="welcome-hero">
    <div class="welcome-logo">&lt;/&gt;</div>
    <h1 class="welcome-title">Principal Backend Engineering Assistant</h1>
    <p class="welcome-subtitle">
        An AI assistant specialized in production-grade backend engineering,
        system design, and distributed systems.
    </p>
</div>
"""

st.set_page_config(
    page_title="Principal Backend Engineering Assistant",
    layout="centered",
    initial_sidebar_state="expanded",
)
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.markdown(
        '<div class="sidebar-brand">Backend Assistant</div>',
        unsafe_allow_html=True,
    )
    if st.button("+ New chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.session_id = str(uuid.uuid4())
        st.rerun()

    st.markdown(
        '<div class="sidebar-section-label">Specialties</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="sidebar-info-card">
            • System Design &amp; Architecture<br>
            • Distributed Systems &amp; Messaging<br>
            • Databases &amp; Query Optimization<br>
            • Latency, Caching &amp; Reliability
        </div>
        """,
        unsafe_allow_html=True,
    )

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

examples = [
    "Explain database connection pooling.",
    "Design a scalable notification system.",
    "How would you troubleshoot high API latency?",
    "Compare Kafka and RabbitMQ.",
]

selected_example = None
welcome_placeholder = st.empty()
if not st.session_state.messages:
    with welcome_placeholder.container():
        st.markdown(WELCOME_HTML, unsafe_allow_html=True)
        for row_start in range(0, len(examples), 2):
            row_cols = st.columns(2)
            for col, example in zip(row_cols, examples[row_start : row_start + 2]):
                if col.button(example, use_container_width=True):
                    selected_example = example

chat_prompt = st.chat_input(
    "Message Principal Backend Engineering Assistant..."
)
prompt = selected_example or chat_prompt

if prompt:
    welcome_placeholder.empty()
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response_text = ""
        response_placeholder = st.empty()
        for chunk in chatbot.stream(
            {"input": prompt},
            config={"configurable": {"session_id": st.session_state.session_id}},
        ):
            if chunk.content:
                response_text += chunk.content
                response_placeholder.markdown(response_text)

    st.session_state.messages.append(
        {"role": "assistant", "content": response_text}
    )
