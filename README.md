---
title: Principal Backend Engineering Assistant
emoji: 🏗️
colorFrom: blue
colorTo: indigo
sdk: gradio
sdk_version: 5.0.0
app_file: app.py
pinned: false
---

# Principal Backend Engineering Assistant

A LangChain chatbot powered by Groq and Gradio. It provides production-oriented guidance on backend architecture, distributed systems, databases, scalability, reliability, security, and performance engineering.

## Features

- Principal-level backend engineering system prompt
- Groq-hosted language model
- Session-based conversation memory
- Token streaming in the Gradio chat interface

## Project Structure

```text
Principal_Backend_Engineering_Assistant/
├── app.py
├── chatbot.py
├── config.py
├── memory.py
├── prompts.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

## Run Locally

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Set your Groq API key as an environment variable:

   ```bash
   export GROQ_API_KEY="your_groq_api_key"
   ```

   On Windows PowerShell:

   ```powershell
   $env:GROQ_API_KEY="your_groq_api_key"
   ```

4. Start the application:

   ```bash
   python app.py
   ```

## Deploy to Hugging Face Spaces

1. Create a new Space and select **Gradio** as the SDK.
2. Upload the project files to the Space repository.
3. Open **Settings → Variables and secrets**.
4. Add `GROQ_API_KEY` as a secret.
5. Optionally add `GROQ_MODEL` as a variable to select another supported Groq model.

Do not commit your API key or `.env` file to GitHub or the Space repository.

## Memory Notes

Conversation history is stored in server memory and separated by Gradio session ID. It is temporary: it is cleared when the application restarts, and it is not shared across multiple application workers. This implementation is intended for a learning project and a single-process deployment, not durable production storage.
