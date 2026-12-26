import os.path
import base64
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import base64
from email.message import EmailMessage
from email.utils import parseaddr
from langfuse import observe


SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.compose"
]


def authenticate_gmail():

    creds = None

    # Check if token already exists
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file(
            "token.json",
            SCOPES
        )

    # Refresh or create new credentials
    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES
            )

            creds = flow.run_local_server(port=0)

        # Save credentials
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    # Build Gmail API service
    service = build("gmail", "v1", credentials=creds)

    return service

def extract_plain_text(part):

    if part.get("mimeType") == "text/plain":

        body = part.get("body", {})
        encoded_data = body.get("data")

        if encoded_data:
            decoded_bytes = base64.urlsafe_b64decode(
                encoded_data + "=" * (-len(encoded_data) % 4)
            )

            return decoded_bytes.decode(
                "utf-8",
                errors="replace"
            )

    # Search inside nested parts
    for sub_part in part.get("parts", []):

        result = extract_plain_text(sub_part)

        if result:
            return result

    return None


def get_latest_email():

    service = authenticate_gmail()

    # Get the latest email from Inbox
    results = service.users().messages().list(
        userId="me",
        labelIds=["INBOX"],
        maxResults=1
    ).execute()

    messages = results.get("messages", [])

    if not messages:
        return None

    message_id = messages[0]["id"]

    # Get full email details
    email = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    # Extract headers
    headers = email["payload"].get("headers", [])

    email_data = {}

    for header in headers:

        name = header["name"].lower()

        if name in ["from", "subject"]:
            email_data[name] = header["value"]

    # Extract email body
    email_body = extract_plain_text(email["payload"])

    return {
        "sender": email_data.get("from", ""),
        "subject": email_data.get("subject", ""),
        "body": email_body or ""
    }

def get_recent_emails(max_results=10):

    service = authenticate_gmail()

    results = service.users().messages().list(
        userId="me",
        labelIds=["INBOX"],
        maxResults=max_results
    ).execute()

    messages = results.get("messages", [])

    emails = []

    for message in messages:

        email = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="metadata",
            metadataHeaders=["From", "Subject"]
        ).execute()

        headers = email["payload"].get("headers", [])

        email_data = {}

        for header in headers:

            name = header["name"].lower()

            if name in ["from", "subject"]:
                email_data[name] = header["value"]

        emails.append({
            "id": message["id"],
            "sender": email_data.get("from", ""),
            "subject": email_data.get("subject", "(No Subject)"),
            "snippet": email.get("snippet", "")
        })

    return emails

@observe(
    name="gmail-create-draft",
    as_type="span",
    capture_input=False,
    capture_output=False
)

def create_gmail_draft(to, subject, body):

    service = authenticate_gmail()

    message = EmailMessage()

    message["To"] = to
    message["Subject"] = subject

    message.set_content(body)

    encoded_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    draft = {
        "message": {
            "raw": encoded_message
        }
    }

    result = service.users().drafts().create(
        userId="me",
        body=draft
    ).execute()

    return result["id"]

@observe(
    name="gmail-read-email",
    as_type="span",
    capture_input=False,
    capture_output=False
)

def get_email_by_id(message_id):

    service = authenticate_gmail()

    email = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    headers = email["payload"].get("headers", [])

    email_data = {}

    for header in headers:
        name = header["name"].lower()

        if name in ["from", "subject"]:
            email_data[name] = header["value"]

    email_body = extract_plain_text(email["payload"])

    return {
        "sender": email_data.get("from", ""),
        "subject": email_data.get("subject", ""),
        "body": email_body or ""
    }