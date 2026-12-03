from google import genai
from google.genai import errors, types
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")


if not api_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables")


SYSTEM_PROMPT = """
you are a helpful learning assistant.
Explain concept clearly and use examples when useful.
If the question is unclear, ask for clarification
"""

def llm_client(user_message: str):
    try:
        client = genai.Client(api_key=api_key)
        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=user_message,
            system_instruction=SYSTEM_PROMPT
        )
        
        return {
            "answer": interaction.output_text,
            "model": "gemini-3.5-flash-lite",
            "token_used": 0,
        }
        
    except errors.ClientError as e:
        if e.code in (400, 401, 403):
            return {
                "answer": "Invalid API key. please check the backend configuration.",
                "model": "error",
                "tokens_used":0
            }
    except errors.APIError:
        raise
