
from dotenv import load_dotenv
from langfuse import get_client

load_dotenv()

from main import generate_email_reply

langfuse = get_client()

try:
    # Synthetic test email - not a real Gmail message
    test_email = """
    Hello,
    I would like to discuss a potential AI project
    collaboration. Are you available for a short meeting?
    """

    reply = generate_email_reply(test_email)

    print("Email generation successful!")
    print("Subject generated:", bool(reply.subject))
    print("Body generated:", bool(reply.body))

finally:
    langfuse.flush()
    print("Langfuse trace flushed.")
