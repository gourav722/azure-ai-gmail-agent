class ConversationMemory:

    def __init__(self):

        # Start every conversation with a system prompt
        self.messages = [
            {
                "role": "system",
                "content": "You are a friendly Azure AI tutor helping Gourav learn Azure AI step by step."
            }
        ]

    def add_user_message(self, message):

        self.messages.append(
            {
                "role": "user",
                "content": message
            }
        )

    def add_ai_message(self, message):

        self.messages.append(
            {
                "role": "assistant",
                "content": message
            }
        )

    def get_messages(self):

        return self.messages

    def clear(self):

        self.messages = [
            {
                "role": "system",
                "content": "You are a friendly Azure AI tutor helping Gourav learn Azure AI step by step."
            }
        ]