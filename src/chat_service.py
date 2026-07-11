from src.llm import ask_llm
from src.system_prompt import SYSTEM_PROMPT


class ChatService:

    def __init__(self):
        self.system_prompt = SYSTEM_PROMPT

    def generate_response(self, messages: list[dict]) -> str:

        system_message = {
            "role": "system",
            "content": self.system_prompt,
            }

        conversation = [system_message] + messages

        return ask_llm(conversation)