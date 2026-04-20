"""
LLM service using the official Groq Python SDK (groq package).
Model: llama3-8b-8192
"""
import os
import logging
from typing import Optional
from groq import Groq, APIError, APIConnectionError, APITimeoutError

logger = logging.getLogger(__name__)

GROQ_MODEL = "llama-3.1-8b-instant"

# Client is instantiated once — reused across requests
_client: Groq = None


def _get_client() -> Groq:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not set in environment variables.")
    return Groq(api_key=api_key)


def generate_reply(text: str, system_prompt: Optional[str] = None) -> str:
    """
    Send a message to Groq and return the assistant reply.

    Args:
        text: User message.
        system_prompt: Optional system prompt override.

    Returns:
        Assistant reply string.

    Raises:
        RuntimeError: On API or network failure.
    """
    client = _get_client()

    messages = [
        {
            "role": "system",
            "content": system_prompt or "You are a helpful, concise AI assistant.",
        },
        {"role": "user", "content": text},
    ]

    try:
        completion = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages,
            temperature=0.7,
            max_tokens=1024,
        )
        reply = completion.choices[0].message.content.strip()
        logger.info(f"Groq reply ({len(reply)} chars): {reply[:80]}...")
        return reply
    except APITimeoutError:
        raise RuntimeError("Groq API request timed out.")
    except APIConnectionError as e:
        raise RuntimeError(f"Groq API connection error: {e}")
    except APIError as e:
        raise RuntimeError(f"Groq API error {e.status_code}: {e.message}")
    except Exception as e:
        raise RuntimeError(f"Unexpected LLM error: {e}")
