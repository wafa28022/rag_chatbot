from dotenv import load_dotenv
import os

load_dotenv()

MODEL_NAME = os.getenv("OLLAMA_MODEL", "llama3.2")
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))