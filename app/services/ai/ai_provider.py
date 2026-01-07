from abc import ABC, abstractmethod
from typing import List
from app.models.schemas import Message


class AIProvider(ABC):
    @abstractmethod
    async def generate_response(self, user_message: str, conversation_history: List[Message]) -> str:
        """Generate a response from the AI provider"""
        pass
