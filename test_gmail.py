from gmail_service import authenticate_gmail

service = authenticate_gmail()

results = service.users().messages().list(
    userId="me",
    labelIds=["INBOX"],
    maxResults=5
).execute()

messages = results.get("messages", [])

for index, message in enumerate(messages):

    email = service.users().messages().get(
        userId="me",
        id=message["id"],
        format="metadata",
        metadataHeaders=["Subject"]
    ).execute()

    headers = email["payload"].get("headers", [])

    subject = next(
        (
            header["value"]
            for header in headers
            if header["name"].lower() == "subject"
        ),
        "No Subject"
    )

    print(f"[{index}] Subject: {subject}")
    print(f"Message ID: {message['id']}")