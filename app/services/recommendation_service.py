import re
import json
from typing import List
from app.models.schemas import ChatRequest, ChatResponse, PerfumeRecommendation
from app.services.ai import get_ai_provider
from app.repositories.perfume_repository import PerfumeRepository


class RecommendationService:
    def __init__(self):
        self.ai_provider = get_ai_provider()
        self.perfume_repository = PerfumeRepository()
    
    async def process_chat(self, request: ChatRequest) -> ChatResponse:
        """Process a chat request and return recommendations"""
        # Get AI response
        ai_response = await self.ai_provider.generate_response(
            request.message,
            request.conversationHistory or []
        )
        
        # Extract recommendations from response
        recommendations = self._extract_recommendations(ai_response)
        
        # If no recommendations found, use sample data
        if not recommendations:
            recommendations = self.perfume_repository.get_sample_perfumes()[:3]
        
        # Clean the response (remove RECOMMENDATIONS section)
        clean_response = re.sub(r'RECOMMENDATIONS:.*', '', ai_response, flags=re.DOTALL).strip()
        
        return ChatResponse(
            response=clean_response,
            recommendations=recommendations
        )
    
    def _extract_recommendations(self, response: str) -> List[PerfumeRecommendation]:
        """Extract perfume recommendations from AI response"""
        try:
            # Look for RECOMMENDATIONS: [...]
            pattern = r'RECOMMENDATIONS:\s*\[(.*?)\]'
            match = re.search(pattern, response, re.DOTALL)
            
            if match:
                json_str = '[' + match.group(1) + ']'
                recommendations_data = json.loads(json_str)
                
                return [
                    PerfumeRecommendation(**rec)
                    for rec in recommendations_data
                ]
        except Exception as e:
            print(f"Error parsing recommendations: {e}")
        
        return []
