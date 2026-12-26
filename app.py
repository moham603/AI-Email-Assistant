import logging

from fastapi import FastAPI, HTTPException
from pydantic import (
    BaseModel,
    Field,
    ValidationError,
    StringConstraints
)
from typing import Annotated

from main import generate_email_reply, EmailReply



# Configure logging
logger = logging.getLogger(__name__)


# Initialize FastAPI
app = FastAPI(
    title="AI Email Assistant API",
    description="An AI-powered API that generates professional email replies using Gemini.",
    version="1.0.0"
)


# Request Model
class EmailRequest(BaseModel):
    email_text: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True,
            min_length=1
        )
    ] = Field(
        description="The original email content"
    )


# Home Endpoint
@app.get("/")
def home():
    return {
        "message": "AI Email Assistant API is running!"
    }


# Generate Email Reply Endpoint
@app.post("/email", response_model=EmailReply)
def receive_email(request: EmailRequest):

    try:
        reply = generate_email_reply(request.email_text)

        logger.info("Email reply generated successfully.")

        return reply

    except ValidationError:
        logger.warning("Gemini returned an invalid email response.")

        raise HTTPException(
            status_code=502,
            detail="Gemini returned an invalid email response."
        )

    except Exception:
        logger.exception(
            "Unexpected error while generating email reply."
        )

        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred."
        )
