"""
llm.py - ONE reusable LLM wrapper for all agents.
Provider: OpenRouter
Swap model name below and all agents update automatically.
"""

from dotenv import load_dotenv
import os
import requests

# Load environment variables
load_dotenv()

# Read API key from .env
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# Model
MODEL = "nvidia/nemotron-3.5-lightning:free"


def ask_llm(prompt: str, system: str | None = None) -> str:
    """
    Universal LLM caller. All agents use this.
    Returns plain text response.

    Pass `system` to anchor instructions in the system role, separate from
    untrusted user/log content (prompt-injection hardening). Legacy callers
    that pass only `prompt` keep the previous single-user-message behaviour.
    """
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    try:
        response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": MODEL,
                "messages": messages,
            },
        )

        response.raise_for_status()

        return response.json()["choices"][0]["message"]["content"].strip()

    except Exception as e:
        return f"LLM_ERROR: {str(e)}"