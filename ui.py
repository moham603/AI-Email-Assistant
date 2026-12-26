

import streamlit as st
from email.utils import parseaddr

from gmail_service import (
    authenticate_gmail,
    get_recent_emails,
    get_email_by_id,
    create_gmail_draft
)

from main import generate_email_reply


# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="AI Email Assistant",
    page_icon="📧",
    layout="wide"
)

st.title("📧 AI Email Assistant")
st.caption("Your personal AI-powered email assistant")


# ==========================================
# Session State
# ==========================================

defaults = {
    "gmail_service": None,
    "emails": [],
    "selected_email_id": None,
    "selected_email_details": None,
    "generated_reply": None,
    "draft_created": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# Sidebar - Gmail Connection
# ==========================================

st.sidebar.title("📧 Gmail Connection")

if st.session_state.gmail_service is None:

    if st.sidebar.button(
        "Connect Gmail",
        use_container_width=True
    ):

        try:
            with st.spinner("Connecting to Gmail..."):

                service = authenticate_gmail()
                st.session_state.gmail_service = service

            st.sidebar.success("Gmail connected!")
            st.rerun()

        except Exception:
            st.sidebar.error("Gmail connection failed.")

else:

    st.sidebar.success("Gmail Connected")


# ==========================================
# Inbox
# ==========================================

if st.session_state.gmail_service is not None:

    st.header("📥 Your Inbox")

    if st.button("🔄 Refresh Inbox"):

        try:
            with st.spinner("Loading emails..."):

                st.session_state.emails = get_recent_emails()

                st.session_state.selected_email_id = None
                st.session_state.selected_email_details = None
                st.session_state.generated_reply = None
                st.session_state.draft_created = False

            st.success("Inbox updated!")
            st.rerun()

        except Exception:
            st.error("Unable to retrieve emails.")

    if not st.session_state.emails:

        st.info("Click Refresh Inbox to load your emails.")

    else:

        st.subheader("Recent Emails")

        for email in st.session_state.emails:

            with st.container(border=True):

                st.write(f"**{email['subject']}**")
                st.caption(email["sender"])
                st.write(email["snippet"])

                if st.button(
                    "Select Email",
                    key=f"select_{email['id']}"
                ):

                    try:
                        with st.spinner("Loading email..."):

                            full_email = get_email_by_id(email["id"])

                            st.session_state.selected_email_id = email["id"]
                            st.session_state.selected_email_details = full_email

                            st.session_state.generated_reply = None
                            st.session_state.draft_created = False

                        st.rerun()

                    except Exception:
                        st.error("Unable to load selected email.")


    # ======================================
    # Selected Email
    # ======================================

    selected_email = st.session_state.selected_email_details

    if selected_email:

        st.divider()

        st.header("📩 Selected Email")

        st.write(f"**Subject:** {selected_email['subject']}")
        st.write(f"**From:** {selected_email['sender']}")

        st.text_area(
            "Original Email",
            value=selected_email["body"],
            height=220,
            disabled=True
        )


        # ==================================
        # Generate AI Reply
        # ==================================

        st.divider()

        st.header("🤖 AI Generated Reply")

        if st.button(
            "✨ Generate AI Reply",
            use_container_width=True
        ):

            if not selected_email["body"].strip():

                st.warning("This email has no readable text.")

            else:

                try:
                    with st.spinner("Gemini is generating your reply..."):

                        reply = generate_email_reply(
                            selected_email["body"]
                        )

                        st.session_state.generated_reply = {
                            "subject": reply.subject,
                            "body": reply.body
                        }

                        st.session_state.draft_created = False

                    st.success("AI reply generated successfully!")

                except Exception:
                    st.error(
                        "Unable to generate a reply. "
                        "Please try again."
                    )


        # ==================================
        # Edit Generated Reply
        # ==================================

        if st.session_state.generated_reply:

            st.subheader("Review and Edit Your Reply")

            edited_subject = st.text_input(
                "Reply Subject",
                value=st.session_state.generated_reply["subject"],
                key="edited_subject"
            )

            edited_body = st.text_area(
                "Reply Body",
                value=st.session_state.generated_reply["body"],
                height=300,
                key="edited_body"
            )


            # ==================================
            # Create Gmail Draft
            # ==================================

            st.divider()

            if st.button(
                "📨 Create Gmail Draft",
                use_container_width=True
            ):

                recipient = parseaddr(
                    selected_email["sender"]
                )[1]

                if not recipient:

                    st.error("Unable to identify the sender's email address.")

                elif not edited_subject.strip() or not edited_body.strip():

                    st.warning("Subject and body cannot be empty.")

                else:

                    try:
                        with st.spinner("Creating Gmail Draft..."):

                            draft_id = create_gmail_draft(
                                to=recipient,
                                subject=edited_subject.strip(),
                                body=edited_body.strip()
                            )

                        st.session_state.draft_created = True

                        st.success("Gmail Draft created successfully!")

                        st.write(f"Draft ID: `{draft_id}`")

                        st.info(
                            "Open Gmail → Drafts to review your new draft."
                        )

                    except Exception:
                        st.error("Unable to create Gmail Draft.")


            if st.session_state.draft_created:

                st.success("Your reply is saved in Gmail Drafts.")


# ==========================================
# Not Connected
# ==========================================

else:

    st.info("Connect your Gmail account to get started.")


# ==========================================
# Footer
# ==========================================

st.divider()

st.caption(
    "AI Email Assistant | Powered by Gemini API, Gmail API and Streamlit"
)
