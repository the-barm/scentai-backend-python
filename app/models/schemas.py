from pydantic import BaseModel, Field
from typing import List, Optional


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    message: str
    conversationHistory: Optional[List[Message]] = []


class PerfumeRecommendation(BaseModel):
    name: str
    brand: str
    price: float


class ChatResponse(BaseModel):
    response: str
    recommendations: List[PerfumeRecommendation]


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str
