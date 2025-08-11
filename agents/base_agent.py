from typing import List, Dict, Optional
from llm import get_chat_model


class ConversationalAgent:
    """Ein einfacher Konversationsagent."""

    def __init__(
        self,
        agent_id: str,
        display_name: str,
        system_instructions: str,
        topic_tags: Optional[List[str]] = None,
    ) -> None:
        self.agent_id = agent_id
        self.display_name = display_name
        self.system_instructions = system_instructions.strip()
        self.topic_tags = topic_tags or []
        self.model = get_chat_model()

    def build_messages(self, user_content: str, context: Optional[str] = None) -> List[Dict[str, str]]:
        system_message = self.system_instructions
        if context:
            system_message = f"{system_message}\n\nKontext:\n{context}"
        return [
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_content},
        ]

    def generate_reply(self, user_message: str, context: Optional[str] = None) -> str:
        messages = self.build_messages(user_message, context)
        return self.model.complete(messages)