from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.services.ai import llm_client


router = APIRouter(prefix='/resources', tags=["resources"])

class ResourcesRequest(BaseModel):
    text: str = Field(..., min_length=20, max_length=5000)
    max_bullets: int = Field(default=4, ge=1, le=10)
    
class ResourcesResponse(BaseModel):
    answer: str
    model: str
    token_used: int
    
@router.post("", response_model=ResourcesResponse)
def recommend_resources(request: ResourcesRequest):
    clean_text = request.text.strip()    
    
    
    if not clean_text.strip():
            raise HTTPException(
                status_code=400,
                detail="Text cannot be empty."
            )
            
    prompt = f"""
    You are an expert learning resource recommendation assistant.

    Analyse the learning content provided below.

    Your tasks:

    1. Identify the main subject and important topics.
    2. Recommend useful learning resources related to the content.
    3. Recommend official documentation where available.
    4. Recommend beginner-friendly tutorials and courses.
    5. Suggest YouTube search topics where useful.
    6. Recommend practical exercises and projects.
    7. Explain briefly why each resource is useful.
    8. Arrange recommendations from beginner to advanced.
    9. Recommend no more than {request.max_bullets} main resources.

    Important instructions:
    - Make recommendations relevant to the submitted content.
    - Prioritise reliable and reputable learning sources.
    - Do not invent website URLs or claim to have verified links.
    - If you are unsure of a specific link, provide the resource name
      and a search phrase instead.
    - Explain everything in simple English.

    Learning content:

    {clean_text}
    """        
    result = llm_client(prompt)    
    return ResourcesResponse(**result) 