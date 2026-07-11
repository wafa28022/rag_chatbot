from ollama import chat

from src.config import MODEL_NAME


def ask_llm(messages: list[dict]) -> str:
    """
    Send a conversation to the language model
    and return the assistant answer.
    """

    response = chat(
        model=MODEL_NAME,
        messages=messages,
    )

    return response["message"]["content"]