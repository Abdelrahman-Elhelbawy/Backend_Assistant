import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
TEMPERATURE = 0.2

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY is not set. Add it to your environment or Hugging Face Space Secrets."
    )
