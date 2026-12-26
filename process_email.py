
import logging
from email.utils import parseaddr

from langfuse import observe

from gmail_service import (
    get_email_by_id,
    create_gmail_draft
)

from main import generate_email_reply


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)

logger = logging.getLogger(__name__)


@observe(
    name="process-email",
    as_type="span",
    capture_input=False,
    capture_output=False
)
def process_email(message_id, create_draft=True):

    logger.info("Email processing started.")

    try:
        # 1. Get selected email
        email = get_email_by_id(message_id)

        if not email:
            logger.warning("Email not found.")
            print("Email not found.")
            return

        logger.info("Email retrieved successfully.")

        # 2. Extract sender address
        sender_email = parseaddr(email["sender"])[1]

        if not sender_email:
            logger.warning("Invalid sender email.")
            print("Invalid sender email.")
            return

        # 3. Prevent automated replies
        if "noreply" in sender_email.lower() or "no-reply" in sender_email.lower():
            logger.info("Automated email detected. Skipping.")
            print("Automated email. Skipping.")
            return

        # 4. Validate email body
        email_text = email["body"]

        if not email_text.strip():
            logger.warning("Email body is empty.")
            print("Email body is empty.")
            return

        # 5. Generate reply using Gemini
        reply = generate_email_reply(email_text)

        logger.info("AI reply generated successfully.")

        print("\nOriginal Subject:")
        print(email["subject"])

        print("\nGenerated Reply Subject:")
        print(reply.subject)

        print("\nGenerated Reply Body:")
        print(reply.body)

        # 6. Dry Run protection
        if not create_draft:
            logger.info("Dry run enabled. Draft creation skipped.")
            print("\nDry Run: Draft creation skipped.")
            return

        # 7. Create Gmail Draft
        draft_id = create_gmail_draft(
            to=sender_email,
            subject=reply.subject,
            body=reply.body
        )

        logger.info("Gmail draft created successfully.")

        print("\nDraft created successfully!")
        print("Draft ID:", draft_id)

    except Exception:
        logger.exception("Email processing failed.")
        raise


if __name__ == "__main__":

    message_id = "1a2aff32a043fcb6"

    process_email(message_id)
