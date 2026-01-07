import httpx
from typing import List
from app.services.ai.ai_provider import AIProvider
from app.models.schemas import Message


class LocalAIProvider(AIProvider):
    def __init__(self, api_url: str, model: str):
        self.api_url = api_url
        self.model = model
        
    async def generate_response(self, user_message: str, conversation_history: List[Message]) -> str:
        try:
            # Build prompt with conversation history
            prompt = "You are a perfume consultant. Help find the perfect fragrance.\n\n"
            
            if conversation_history:
                for msg in conversation_history:
                    prompt += f"{msg.role}: {msg.content}\n"
            
            prompt += f"user: {user_message}\nassistant: "
            
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False
            }
            
            async with httpx.AsyncClient(timeout=60.0) as client:
                response = await client.post(
                    self.api_url,
                    json=payload
                )
                response.raise_for_status()
                
                data = response.json()
                return data.get("response", "")
                
        except Exception as e:
            print(f"Error calling Local AI API: {e}")
            return "I apologize, but I'm having trouble processing your request. Please try again."
