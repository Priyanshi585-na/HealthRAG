from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-3.8-flash"

def generate_answer(query, context):
    prompt = f"""
    You are a healthcare FAQ assistant.
    Answer the user's question using ONLY the provided medical context.

    Instructions:
    1. Do no invent medical information.
    2. If the context does not contain answer, then just state that you don't have enough information.
    3. Do not diagnose medical conditions.
    4. Do not prescribe medications.
    
    MEDICAL CONTEXT:
    {context}

    USER QUERY:
    {query}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text