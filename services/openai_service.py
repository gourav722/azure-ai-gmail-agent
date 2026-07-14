from openai import OpenAI
from dotenv import load_dotenv
import os

from memory.conversation_memory import ConversationMemory


class OpenAIService:

    def __init__(self):

        load_dotenv()

        self.client = OpenAI(
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
            base_url=os.getenv("AZURE_OPENAI_ENDPOINT")
        )

        self.model = os.getenv("AZURE_OPENAI_DEPLOYMENT")

        # Create Conversation Memory
        self.memory = ConversationMemory()

    def chat(self, message):

        # Store user message
        self.memory.add_user_message(message)

        # Call Azure OpenAI
        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.memory.get_messages()
        )

        ai_response = response.choices[0].message.content

        # Store AI response
        self.memory.add_ai_message(ai_response)

        return ai_response