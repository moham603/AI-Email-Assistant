
import os
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field, ValidationError
import sys
from google.genai import errors
from langfuse import observe

# 1. Load environment variables
load_dotenv()

# 2. Initialize Gemini client
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found!")

client = genai.Client(api_key=api_key)

# 3. Define Pydantic Model
class EmailReply(BaseModel):
    subject: str = Field(min_length=1, max_length=200)
    body: str = Field(min_length=1)

# 4. Define System Instructions
system_prompt = """
You are a professional AI Email Assistant.

Rules:
- Write polite and professional email replies.
- Keep replies concise.
- Never invent facts or information.
- Never promise actions that were not confirmed.
- Use placeholders when important information is missing.
"""

# 5. Generate Email Reply Function
@observe(
    name="generate-email-reply",
    as_type="generation",
    capture_input=False,
    capture_output=False
)

def generate_email_reply(incoming_email: str) -> EmailReply:

    if not incoming_email.strip():
        raise ValueError("Email cannot be empty!")

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        system_instruction=system_prompt,
        input=incoming_email,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": EmailReply.model_json_schema()
        }
    )

    reply = EmailReply.model_validate_json(interaction.output_text)

    return reply