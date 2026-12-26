
from dotenv import load_dotenv
from langfuse import get_client

load_dotenv()

from process_email import process_email

# Use the existing test email ID from process_email.py
message_id = "1a2aff32a043fcb6"

try:
    process_email(
        message_id=message_id,
        create_draft=False
    )

finally:
    langfuse = get_client()
    langfuse.flush()
    print("\nLangfuse traces flushed.")
