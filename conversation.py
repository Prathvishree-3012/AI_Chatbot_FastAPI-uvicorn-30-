class ConversationManager:

    def __init__(self, max_context_tokens=8000):
        self.conversations = {}
        self.max_context_tokens = max_context_tokens

    def add_message(self, conversation_id, role, message):

        if conversation_id not in self.conversations:
            self.conversations[conversation_id] = []

        self.conversations[conversation_id].append({
            "role": role,
            "parts": [{"text": message}]
        })

        self.manage_context(conversation_id)

    def manage_context(self, conversation_id):

        history = self.conversations[conversation_id]

        total_tokens = sum(
            max(1, len(item["parts"][0]["text"]) // 4)
            for item in history
        )

        while total_tokens > self.max_context_tokens and len(history) > 1:

            removed = history.pop(0)

            total_tokens -= max(
                1, len(removed["parts"][0]["text"]) // 4
            )

    def get_history(self, conversation_id):
        return self.conversations.get(conversation_id, [])

    def clear_conversation(self, conversation_id):
        self.conversations.pop(conversation_id, None)

