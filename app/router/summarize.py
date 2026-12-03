from fastapi import APIRouter,HTTPException
from pydantic import BaseModel, Field
from app.services.ai import llm_client

router = APIRouter(prefix='/summarize', tags=["summarize"])

class SummarizeRequest(BaseModel):
    text: str = Field(..., min_length=20, max_length=5000)
    max_bullets: int = Field(defaults=3, ge=1, le=5)
    
class SummarizeResponse(BaseModel):
    summary: list
    word_count: int
    
@router.post("", response_model=SummarizeResponse)
def summarize(request: SummarizeRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    try:
        prompt = f"""
        Please summarise the following text in {request.max_bullets} bullets:{request.text}
        """
        
        response = llm_client(prompt)
        
        # Extract the actualAI response
        answer = response["answer"]
        
        bullets = [
            bullet.strip().lstrip("-* ")
            for bullet in answer.split("\n")
            if bullet.strip()
        ]
        
        return SummarizeResponse(
            summary = bullets[:request.max_bullets],
            word_count=len(request.text.split())
        )
        
    except:
        raise HTTPException(
            status_code=500, detail="Failed to generate summary"
        )    