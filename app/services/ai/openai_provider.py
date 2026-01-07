import httpx
import json
from typing import List
from app.services.ai.ai_provider import AIProvider
from app.models.schemas import Message


class OpenAIProvider(AIProvider):
    def __init__(self, api_key: str, model: str, api_url: str):
        self.api_key = api_key
        self.model = model
        self.api_url = api_url
        
    async def generate_response(self, user_message: str, conversation_history: List[Message]) -> str:
        try:
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}"
            }
            
            messages = [
                {
                    "role": "system",
                    "content": """You are a knowledgeable perfume consultant. Help customers find their perfect fragrance.
When recommending perfumes, provide specific names, brands, and descriptions.
Format your response naturally, and at the end, include a JSON section with recommendations:

RECOMMENDATIONS:
[{"name": "Perfume Name", "brand": "Brand", "notes": "Top, Heart, Base notes", "price": 120.00, "matchScore": 0.95, "description": "Brief description"}]
"""
                }
            ]
            
            # Add conversation history
            if conversation_history:
                for msg in conversation_history:
                    messages.append({
                        "role": msg.role,
                        "content": msg.content
                    })
            
            # Add current user message
            messages.append({
                "role": "user",
                "content": user_message
            })
            
            payload = {
                "model": self.model,
                "messages": messages
            }
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    self.api_url,
                    headers=headers,
                    json=payload
                )
                response.raise_for_status()
                
                data = response.json()
                return data["choices"][0]["message"]["content"]
                
        except Exception as e:
            print(f"Error calling OpenAI API: {e}")
            return "I apologize, but I'm having trouble connecting to my knowledge base. Please try again."
