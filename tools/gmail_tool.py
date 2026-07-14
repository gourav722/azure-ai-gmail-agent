from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials

from googleapiclient.discovery import build

import os
import base64
from email import message_from_bytes

# Gmail Readonly Permission
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


class GmailTool:

    def __init__(self):

        self.service = self.authenticate()

    def authenticate(self):

        creds = None

        # Load existing token
        if os.path.exists("token.json"):
            creds = Credentials.from_authorized_user_file(
                "token.json",
                SCOPES
            )

        # Login if required
        if not creds or not creds.valid:

            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())

            else:

                flow = InstalledAppFlow.from_client_secrets_file(
                    "credentials.json",
                    SCOPES
                )

                creds = flow.run_local_server(port=0)

            with open("token.json", "w") as token:
                token.write(creds.to_json())

        return build("gmail", "v1", credentials=creds)

    def get_latest_emails(self, max_results=5):

        results = self.service.users().messages().list(
            userId="me",
            maxResults=max_results
        ).execute()

        messages = results.get("messages", [])

        emails = []

        for message in messages:

            msg = self.service.users().messages().get(
                userId="me",
                id=message["id"]
            ).execute()

            headers = msg["payload"]["headers"]

            subject = ""
            sender = ""

            for header in headers:

                if header["name"] == "Subject":
                    subject = header["value"]

                elif header["name"] == "From":
                    sender = header["value"]

            emails.append(
                {
                    "from": sender,
                    "subject": subject
                }
            )

        return emails