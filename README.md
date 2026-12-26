# AI Email Assistant

An AI-powered email assistant that connects to Gmail, analyzes incoming emails, and generates professional, context-aware replies using Google Gemini. Users can review and edit generated responses before saving them as Gmail drafts.

## Overview

AI Email Assistant simplifies email management by combining Large Language Models (LLMs), Gmail API integration, and an interactive web interface.

The application retrieves recent emails, processes their content, generates relevant replies, and allows users to save responses directly to Gmail as drafts.

**Important:** The application creates drafts only. It does not automatically send emails.

## Key Features

- **Gmail Integration:** Securely authenticate and access recent emails.
- **AI-Powered Reply Generation:** Generate professional email replies using Google Gemini.
- **Editable Responses:** Review and modify generated subject lines and email bodies.
- **Gmail Draft Creation:** Save generated replies directly to Gmail drafts.
- **Interactive Web Interface:** Manage emails through a Streamlit dashboard.
- **REST API:** Expose email reply generation through FastAPI.
- **Input Validation:** Validate requests and generated email responses using Pydantic.
- **Observability:** Monitor application execution and AI operations using Langfuse.
- **Error Handling:** Handle API errors, validation failures, and integration issues.

## Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM | Google Gemini |
| AI Integration | Google GenAI SDK |
| Email Integration | Gmail API |
| Frontend | Streamlit |
| Backend | FastAPI |
| Data Validation | Pydantic |
| Observability | Langfuse |
| Authentication | Google OAuth 2.0 |
| Server | Uvicorn |
| Version Control | Git & GitHub |

## Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit UI]
    B --> C[Gmail OAuth Authentication]
    C --> D[Gmail API]
    D --> E[Retrieve Recent Emails]
    E --> F[Email Processing]
    F --> G[Google Gemini]
    G --> H[Generate Email Reply]
    H --> I[Review and Edit Response]
    I --> J[Create Gmail Draft]

    F --> K[Langfuse Observability]
    G --> K
    B --> L[FastAPI REST API]
```

## Project Structure

```text
AI-Email-Assistant/
│
├── app.py                  # FastAPI application
├── main.py                 # Gemini reply generation
├── gmail_service.py        # Gmail API integration
├── process_email.py        # Email processing workflow
├── ui.py                   # Streamlit user interface
│
├── test_api_error.py       # API error handling tests
├── test_gmail.py           # Gmail integration tests
├── test_langfuse.py        # Langfuse tests
├── test_process_trace.py   # Processing and tracing tests
├── test_trace.py           # Tracing tests
├── test_validation.py      # Input validation tests
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/moham603/AI-Email-Assistant.git
cd AI-Email-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key

LANGFUSE_SECRET_KEY=your_langfuse_secret_key
LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
LANGFUSE_BASE_URL=your_langfuse_host
```

Never commit your `.env` file or OAuth credentials to GitHub.

### 5. Configure Gmail API

1. Open the [Google Cloud Console](https://console.cloud.google.com/).
2. Create or select a Google Cloud project.
3. Enable the Gmail API.
4. Configure the OAuth consent screen.
5. Create OAuth 2.0 Desktop App credentials.
6. Download the credentials file.
7. Save it as `credentials.json` in the project root.
8. Complete the OAuth authentication flow when running the application.

### 6. Run the Application

**Streamlit Interface**

```bash
streamlit run ui.py
```

**FastAPI Backend**

```bash
uvicorn app:app --reload
```

Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## How It Works

1. Connect your Gmail account using Google OAuth 2.0.
2. Retrieve recent emails from your inbox.
3. Select an email to process.
4. Send the email content to Google Gemini.
5. Generate a professional reply.
6. Review and edit the generated response.
7. Save the response as a Gmail draft.

## Observability

Langfuse is integrated to provide visibility into application execution and AI operations.

It helps monitor:
- Execution traces.
- AI operation latency.
- Workflow performance.
- Errors and failures.

Sensitive email content is excluded from trace input and output capture.

## Security Considerations

- Gmail authentication uses Google OAuth 2.0.
- API keys and credentials are stored outside source control.
- Generated replies require user review.
- The application creates Gmail drafts rather than sending emails automatically.
- Sensitive email content is excluded from Langfuse trace capture.

## Future Improvements

- Email classification and prioritization.
- Multiple reply tones and writing styles.
- Conversation-aware reply generation.
- Advanced prompt customization.
- Automated evaluation of generated responses.
- Deployment with Docker and cloud hosting.

## Author

**Mohamed Abdelaziz**

- GitHub: [@moham603](https://github.com/moham603)
- Project Repository: [AI Email Assistant](https://github.com/moham603/AI-Email-Assistant)

---

*Built with Python, Google Gemini, Gmail API, FastAPI, Streamlit, and Langfuse.*
