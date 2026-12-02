from openai import OpenAI

from app import config


class LLMNotConfiguredError(Exception):
    """Raised when GROQ_API_KEY is missing."""


def ask_llm(messages, json_mode=False):
    """Send a list of chat messages to Groq and return the reply text.

    json_mode=True forces the model to answer with valid JSON.
    We do not set a temperature, because some newer models only accept the default."""
    if not config.GROQ_API_KEY:
        raise LLMNotConfiguredError("GROQ_API_KEY is not set")

    client = OpenAI(
        api_key=config.GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1",
        timeout=30,
    )

    extra_options = {}
    if json_mode:
        extra_options["response_format"] = {"type": "json_object"}

    response = client.chat.completions.create(
        model=config.GROQ_MODEL, messages=messages, **extra_options
    )
    return response.choices[0].message.content
