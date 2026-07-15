from langchain_mistralai import ChatMistralAI

from app.settings import settings


def get_llm() -> ChatMistralAI:
    return ChatMistralAI(
        model=settings.MODEL_NAME,
        api_key=settings.MISTRAL_API_KEY,
        temperature=0.3,
    )