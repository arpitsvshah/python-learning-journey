"""Night 16: a small wrapper around the local AI model."""

import os
from dataclasses import dataclass

from dotenv import load_dotenv
from ollama import Client

load_dotenv()


@dataclass(frozen=True)
class Settings:
    """Values from .env, with defaults if it's missing."""

    model: str = os.getenv("AI_MODEL", "qwen3:8b")
    host: str = os.getenv("AI_HOST", "http://localhost:11434")
    temperature: float = float(os.getenv("AI_TEMPERATURE", 0.2))


SETTINGS = Settings()
client = Client(host=SETTINGS.host)


def ask(prompt: str, system: str = "You are a concise assistant") -> str:
    """Send one question to the model and return its answer."""
    response = client.chat(
        model=SETTINGS.model,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
        think=False,
        options={"temperature": SETTINGS.temperature},
    )
    return response.message.content or ""

def ask_stream(prompt: str, system: str = "You are a concise assistant"):
    """Send one question to the model and return its answer as a stream."""
    stream = client.chat(
        model=SETTINGS.model,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
        think=False,
        options={"temperature": SETTINGS.temperature},
        stream=True,
    )
    for chunk in stream:
        print(chunk.message.content or "", end="", flush=True)
    print()
