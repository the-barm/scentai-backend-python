from app.services.ai.ai_provider import AIProvider
from app.services.ai.openai_provider import OpenAIProvider
from app.services.ai.local_provider import LocalAIProvider
from app.config.settings import settings


def get_ai_provider() -> AIProvider:
    """Factory function to get the configured AI provider"""
    provider = settings.AI_PROVIDER.lower()
    
    if provider == "openai":
        return OpenAIProvider(
            api_key=settings.OPENAI_API_KEY,
            model=settings.OPENAI_MODEL,
            api_url=settings.OPENAI_API_URL
        )
    elif provider == "local":
        return LocalAIProvider(
            api_url=settings.LOCAL_AI_URL,
            model=settings.LOCAL_AI_MODEL
        )
    else:
        raise ValueError(f"Unknown AI provider: {provider}")


__all__ = ["AIProvider", "OpenAIProvider", "LocalAIProvider", "get_ai_provider"]
