import uuid

import streamlit as st

from chatbot import chatbot


CUSTOM_CSS = """
<style>
:root {
    --bg-canvas: #142128;
    --bg-surface: #192a33;
    --bg-code: #0c1419;
    --blue-deep: #064b76;
    --blue-accent: #2e83b9;
    --ice-blue: #bce2fa;
    --text-primary: #f0f8ff;
    --text-secondary: #9ecce8;
}

/* App Canvas & Top/Bottom Chrome */
html, body, .stApp, [data-testid="stAppViewContainer"] {
    background-color: var(--bg-canvas) !important;
    background-image:
        radial-gradient(ellipse 80% 45% at 50% -10%, rgba(6, 75, 118, 0.48), transparent 70%) !important;
    color: var(--text-primary) !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
}

[data-testid="stHeader"] {
    background: rgba(20, 33, 40, 0.85) !important;
    backdrop-filter: blur(8px);
}

[data-testid="stBottom"],
[data-testid="stBottomBlockContainer"],
[data-testid="stBottom"] > div {
    background-color: var(--bg-canvas) !important;
    border-top: 1px solid rgba(46, 131, 185, 0.22) !important;
}

.block-container {
    max-width: 960px !important;
    padding-top: 1.5rem !important;
    padding-bottom: 2rem !important;
}

/* Header Banner */
.app-header {
    display: flex;
    flex-direction: column;
    gap: 6px;
    background: linear-gradient(135deg, #192a33 0%, rgba(6, 75, 118, 0.58) 100%);
    border: 1px solid rgba(46, 131, 185, 0.45);
    border-radius: 16px;
    padding: 20px 24px;
    margin-bottom: 18px;
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.3);
}

.app-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    width: fit-content;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--ice-blue);
    background: rgba(6, 75, 118, 0.78);
    border: 1px solid rgba(46, 131, 185, 0.65);
    padding: 4px 11px;
    border-radius: 999px;
}

.app-badge-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--ice-blue);
    box-shadow: 0 0 8px var(--blue-accent);
}

.app-title {
    margin: 2px 0 0 0;
    font-size: 1.55rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: var(--text-primary);
}

.app-subtitle {
    margin: 0;
    font-size: 0.94rem;
    line-height: 1.5;
    color: var(--ice-blue);
}

/* Chat Messages */
[data-testid="stChatMessage"] {
    background-color: var(--bg-surface) !important;
    border: 1px solid rgba(46, 131, 185, 0.28) !important;
    border-radius: 14px !important;
    padding: 14px 18px !important;
    margin-bottom: 12px !important;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.2) !important;
}

/* User Message Bubble */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
    background: linear-gradient(135deg, #064b76 0%, #195f8c 100%) !important;
    border: 1px solid rgba(188, 226, 250, 0.35) !important;
}

/* Assistant Message Bubble */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
    background-color: var(--bg-surface) !important;
    border-left: 3px solid var(--blue-accent) !important;
}

/* Avatars */
[data-testid="stChatMessageAvatarUser"] {
    background-color: var(--blue-accent) !important;
    color: #ffffff !important;
}

[data-testid="stChatMessageAvatarAssistant"] {
    background-color: var(--blue-deep) !important;
    color: var(--ice-blue) !important;
}

/* High-Contrast Markdown Text */
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] td,
[data-testid="stChatMessage"] th,
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: var(--text-primary) !important;
    line-height: 1.62 !important;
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

/* Inline & Block Code */
[data-testid="stChatMessage"] code {
    background-color: rgba(6, 75, 118, 0.6) !important;
    color: var(--ice-blue) !important;
    border: 1px solid rgba(46, 131, 185, 0.42) !important;
    border-radius: 5px !important;
    padding: 1px 6px !important;
    font-size: 0.88em !important;
}

[data-testid="stChatMessage"] pre {
    background-color: var(--bg-code) !important;
    border: 1px solid var(--blue-deep) !important;
    border-radius: 10px !important;
    padding: 12px 14px !important;
}

[data-testid="stChatMessage"] pre code {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
    color: var(--text-primary) !important;
}

/* Example Prompt Buttons */
.stButton > button {
    background-color: var(--bg-surface) !important;
    color: var(--ice-blue) !important;
    border: 1px solid var(--blue-deep) !important;
    border-radius: 12px !important;
    padding: 10px 12px !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    line-height: 1.35 !important;
    min-height: 56px !important;
    transition: all 0.16s ease !important;
}

.stButton > button:hover {
    background-color: var(--blue-deep) !important;
    border-color: var(--blue-accent) !important;
    color: #ffffff !important;
    box-shadow: 0 4px 12px rgba(46, 131, 185, 0.28) !important;
    transform: translateY(-1px);
}

.stButton > button:focus {
    box-shadow: 0 0 0 2px rgba(46, 131, 185, 0.45) !important;
    color: #ffffff !important;
}

/* Chat Input */
[data-testid="stChatInput"] > div {
    background-color: var(--bg-surface) !important;
    border: 1px solid var(--blue-deep) !important;
    border-radius: 14px !important;
}

[data-testid="stChatInput"] > div:focus-within {
    border-color: var(--blue-accent) !important;
    box-shadow: 0 0 0 2px rgba(46, 131, 185, 0.32) !important;
}

[data-testid="stChatInput"] textarea {
    color: var(--text-primary) !important;
    caret-color: var(--ice-blue) !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: var(--text-secondary) !important;
    opacity: 0.85 !important;
}

[data-testid="stChatInputSubmitButton"] {
    background-color: var(--blue-accent) !important;
    color: #ffffff !important;
    border-radius: 10px !important;
}

[data-testid="stChatInputSubmitButton"]:hover {
    background-color: #3795d1 !important;
}
</style>
"""

HEADER_HTML = """
<div class="app-header">
    <div class="app-badge">
        <span class="app-badge-dot"></span>
        Backend Architecture &amp; Distributed Systems
    </div>
    <h1 class="app-title">Principal Backend Engineering Assistant</h1>
    <p class="app-subtitle">
        An AI assistant specialized in production-grade backend engineering,
        system design, and distributed systems.
    </p>
</div>
"""

st.set_page_config(
    page_title="Principal Backend Engineering Assistant",
    layout="centered",
)
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
st.markdown(HEADER_HTML, unsafe_allow_html=True)

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

examples = [
    "Explain database connection pooling.",
    "Design a scalable notification system.",
    "How would you troubleshoot high API latency?",
    "Compare Kafka and RabbitMQ.",
]
example_columns = st.columns(4)
selected_example = None
for column, example in zip(example_columns, examples):
    if column.button(example, use_container_width=True):
        selected_example = example

chat_prompt = st.chat_input(
    "Ask about system design, databases, distributed systems, or latency..."
)
prompt = selected_example or chat_prompt

if prompt:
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
