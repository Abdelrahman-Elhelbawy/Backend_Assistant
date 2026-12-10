import os
import gradio as gr

from chatbot import chatbot


def respond(message: str, history: list, request: gr.Request):
    session_id = request.session_hash
    response_text = ""

    for chunk in chatbot.stream(
        {"input": message},
        config={"configurable": {"session_id": session_id}},
    ):
        if chunk.content:
            response_text += chunk.content
            yield response_text


CUSTOM_CSS = """
:root {
    --bg-primary: #142128;
    --bg-secondary: #064b76;
    --accent-primary: #2e83b9;
    --text-ice: #bce2fa;
}

body, .gradio-container {
    background: radial-gradient(circle at top right, #064b76 0%, #142128 48%, #0e181d 100%) !important;
    color: var(--text-ice) !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
}

.gradio-container {
    max-width: 1120px !important;
    margin: 0 auto !important;
    padding: 20px 24px 24px !important;
}

/* Header Banner */
.app-header {
    background: linear-gradient(135deg, rgba(20, 33, 40, 0.96) 0%, rgba(6, 75, 118, 0.72) 100%);
    border: 1px solid rgba(46, 131, 185, 0.45);
    border-radius: 16px;
    padding: 20px 24px;
    margin-bottom: 14px;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
    backdrop-filter: blur(10px);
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
    letter-spacing: -0.02em;
    color: #bce2fa;
}

.app-subtitle {
    margin: 0;
    font-size: 0.94rem;
    line-height: 1.5;
    color: rgba(188, 226, 250, 0.82);
}

/* Chat Container */
.chatbot, [data-testid="chatbot"] {
    background: rgba(20, 33, 40, 0.88) !important;
    border: 1px solid rgba(6, 75, 118, 0.85) !important;
    border-radius: 16px !important;
    box-shadow: 0 14px 36px rgba(0, 0, 0, 0.32) !important;
}

/* Message Bubbles */
.message.user, [data-testid="user"] {
    background: linear-gradient(135deg, #064b76 0%, #2e83b9 100%) !important;
    border: 1px solid rgba(188, 226, 250, 0.28) !important;
    color: #ffffff !important;
    border-radius: 14px 14px 4px 14px !important;
    box-shadow: 0 4px 14px rgba(6, 75, 118, 0.35) !important;
}

.message.bot, [data-testid="bot"] {
    background: rgba(20, 33, 40, 0.96) !important;
    border: 1px solid rgba(46, 131, 185, 0.3) !important;
    border-left: 3px solid #2e83b9 !important;
    color: #e6f4fd !important;
    border-radius: 14px 14px 14px 4px !important;
}

/* Markdown & Code inside Chat */
.message.bot code, [data-testid="bot"] code {
    background: rgba(6, 75, 118, 0.45) !important;
    color: #bce2fa !important;
    border: 1px solid rgba(46, 131, 185, 0.3) !important;
    border-radius: 5px !important;
    padding: 1px 5px !important;
}

.message.bot pre, [data-testid="bot"] pre {
    background: #0d171d !important;
    border: 1px solid rgba(6, 75, 118, 0.85) !important;
    border-radius: 10px !important;
}

/* Input Area */
.multimodal-textbox, textarea, input[type="text"] {
    background: rgba(20, 33, 40, 0.95) !important;
    color: #bce2fa !important;
    border-color: rgba(6, 75, 118, 0.9) !important;
}

textarea::placeholder {
    color: rgba(188, 226, 250, 0.5) !important;
}

.multimodal-textbox:focus-within, textarea:focus {
    border-color: #2e83b9 !important;
    box-shadow: 0 0 0 2px rgba(46, 131, 185, 0.28) !important;
}

/* Primary Submit & Action Buttons */
button.primary, button[type="submit"], .submit-button {
    background: linear-gradient(135deg, #2e83b9 0%, #064b76 100%) !important;
    color: #ffffff !important;
    border: 1px solid rgba(188, 226, 250, 0.3) !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    transition: all 0.18s ease !important;
}

button.primary:hover, button[type="submit"]:hover, .submit-button:hover {
    background: linear-gradient(135deg, #3795d1 0%, #2e83b9 100%) !important;
    box-shadow: 0 4px 16px rgba(46, 131, 185, 0.4) !important;
    transform: translateY(-1px);
}

/* Example Chips */
.examples button, .gallery-item, [data-testid="examples"] button {
    background: rgba(20, 33, 40, 0.9) !important;
    color: #bce2fa !important;
    border: 1px solid rgba(6, 75, 118, 0.9) !important;
    border-radius: 999px !important;
    font-size: 0.85rem !important;
    transition: all 0.18s ease !important;
}

.examples button:hover, .gallery-item:hover, [data-testid="examples"] button:hover {
    background: rgba(6, 75, 118, 0.85) !important;
    border-color: #2e83b9 !important;
    color: #ffffff !important;
    box-shadow: 0 4px 12px rgba(46, 131, 185, 0.25) !important;
}

/* Secondary / Clear / Retry Buttons */
button.secondary {
    background: rgba(20, 33, 40, 0.9) !important;
    color: #bce2fa !important;
    border: 1px solid rgba(6, 75, 118, 0.85) !important;
    border-radius: 10px !important;
}

button.secondary:hover {
    background: rgba(6, 75, 118, 0.65) !important;
    border-color: #2e83b9 !important;
}

footer {
    opacity: 0.65;
}
"""

THEME = gr.themes.Base(
    primary_hue=gr.themes.Color(
        c50="#bce2fa",
        c100="#bce2fa",
        c200="#8ecbf2",
        c300="#5eb0e4",
        c400="#2e83b9",
        c500="#2e83b9",
        c600="#064b76",
        c700="#064b76",
        c800="#142128",
        c900="#142128",
        c950="#0e181d",
    ),
    neutral_hue=gr.themes.Color(
        c50="#bce2fa",
        c100="#a8d5f2",
        c200="#7fb4d6",
        c300="#5689aa",
        c400="#36627e",
        c500="#24475c",
        c600="#1b3442",
        c700="#142128",
        c800="#142128",
        c900="#0e181d",
        c950="#0a1216",
    ),
).set(
    body_background_fill="#142128",
    body_text_color="#bce2fa",
    block_background_fill="#142128",
    block_border_color="#064b76",
    block_label_text_color="#bce2fa",
    input_background_fill="#142128",
    input_border_color="#064b76",
    input_border_color_focus="#2e83b9",
    button_primary_background_fill="#2e83b9",
    button_primary_background_fill_hover="#064b76",
    button_primary_text_color="#ffffff",
    button_secondary_background_fill="#142128",
    button_secondary_border_color="#064b76",
    button_secondary_text_color="#bce2fa",
)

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


with gr.Blocks(
    title="Principal Backend Engineering Assistant",
    theme=THEME,
    css=CUSTOM_CSS,
    fill_height=True,
) as demo:
    gr.HTML(HEADER_HTML)
    gr.ChatInterface(
        fn=respond,
        chatbot=gr.Chatbot(
            show_label=False,
            render_markdown=True,
        ),
        textbox=gr.Textbox(
            placeholder="Ask about system design, databases, distributed systems, or latency...",
            show_label=False,
            container=False,
            scale=7,
        ),
        examples=[
            "Explain database connection pooling.",
            "Design a scalable notification system.",
            "How would you troubleshoot high API latency?",
            "Compare Kafka and RabbitMQ.",
        ],
    )


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.getenv("PORT", "7860")),
        show_error=True,
    )
