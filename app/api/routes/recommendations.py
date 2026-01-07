from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest, ChatResponse, HealthResponse
from app.services.recommendation_service import RecommendationService
from app.config.settings import settings

router = APIRouter()
recommendation_service = RecommendationService()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Process a chat message and return AI-generated recommendations
    """
    try:
        response = await recommendation_service.process_chat(request)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health", response_model=HealthResponse)
async def health():
    """
    Health check endpoint
    """
    return HealthResponse(
        status="UP",
        service="ScentAI Recommendation Service",
        version=settings.APP_VERSION
    )
