from google import genai
from dotenv import load_dotenv
import os

from memory.memory_manager import load_memory

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_response(message):

    history = load_memory()

    context = "\n".join(
        [
            f"{item['role']}: {item['message']}"
            for item in history[-10:]
        ]
    )

    prompt = f"""
Previous conversation:

{context}

User:
{message}

Assistant:
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text