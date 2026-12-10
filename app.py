import uuid

import streamlit as st

from chatbot import chatbot


CUSTOM_CSS = """
<style>
:root {
    --bg-primary: #142128;
    --bg-secondary: #064b76;
    --accent-primary: #2e83b9;
    --text-ice: #bce2fa;
}

.stApp {
    background: radial-gradient(circle at top right, #064b76 0%, #142128 48%, #0e181d 100%);
    color: var(--text-ice);
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}

.block-container {
    max-width: 1120px;
    padding-top: 20px;
    padding-bottom: 24px;
}

.app-header {
    background: linear-gradient(135deg, rgba(20, 33, 40, 0.96) 0%, rgba(6, 75, 118, 0.72) 100%);
    border: 1px solid rgba(46, 131, 185, 0.45);
    border-radius: 16px;
    padding: 20px 24px;
    margin-bottom: 14px;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
}

.app-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #bce2fa;
    background: rgba(46, 131, 185, 0.22);
    border: 1px solid rgba(188, 226, 250, 0.28);
    padding: 4px 10px;
    border-radius: 999px;
    margin-bottom: 10px;
}

.app-badge-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #2e83b9;
    box-shadow: 0 0 8px #bce2fa;
}

.app-title {
    margin: 0 0 6px 0;
    font-size: 1.55rem;
    font-weight: 700;
    color: #bce2fa;
}

.app-subtitle {
    margin: 0;
    font-size: 0.94rem;
    line-height: 1.5;
    color: rgba(188, 226, 250, 0.82);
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

st.set_page_config(page_title="Principal Backend Engineering Assistant")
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
