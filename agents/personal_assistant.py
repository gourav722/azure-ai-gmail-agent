from services.openai_service import OpenAIService
from tools.gmail_tool import GmailTool


class PersonalAssistant:

    def __init__(self):

        self.ai = OpenAIService()
        self.gmail = GmailTool()

    def ask(self, question):

        question_lower = question.lower()

        if "email" in question_lower or "gmail" in question_lower:

            emails = self.gmail.get_latest_emails()

            return "\n".join(
                [
                    f"From: {email['from']}\nSubject: {email['subject']}"
                    for email in emails
                ]
            )

        return self.ai.chat(question)