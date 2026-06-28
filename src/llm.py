from ollama import chat
from src.config import MODEL_NAME

def ask_llm(question: str):

    response = chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response["message"]["content"]