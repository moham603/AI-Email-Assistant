
from dotenv import load_dotenv
from langfuse import get_client

# Load .env before initializing Langfuse
load_dotenv(override=True)

# Initialize Langfuse
langfuse = get_client()

try:
    if langfuse.auth_check():
        print("Langfuse authentication successful!")
        print("Client is ready.")
    else:
        print("Authentication failed.")

except Exception as e:
    print("Authentication error:", type(e).__name__)

finally:
    langfuse.flush()
