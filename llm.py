from typing import List, Dict
import config


class ChatModel:
    def complete(self, messages: List[Dict[str, str]]) -> str:
        raise NotImplementedError


class DummyChatModel(ChatModel):
    def complete(self, messages: List[Dict[str, str]]) -> str:
        last_user = next((m.get("content", "") for m in reversed(messages) if m.get("role") == "user"), "")
        return f"[Dummy-Antwort] {last_user[:160]}"


def get_chat_model() -> ChatModel:
    if not config.OPENAI_API_KEY:
        return DummyChatModel()

    try:
        from openai import OpenAI  # type: ignore
        client = OpenAI()
    except Exception:
        return DummyChatModel()

    class OpenAIChatModel(ChatModel):
        def complete(self, messages: List[Dict[str, str]]) -> str:
            resp = client.chat.completions.create(
                model=config.DEFAULT_MODEL,
                messages=messages,
                temperature=0.3,
            )
            return resp.choices[0].message.content or ""

    return OpenAIChatModel()