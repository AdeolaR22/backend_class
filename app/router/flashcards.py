from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.services.ai import llm_client
import json


router = APIRouter(prefix='/flashcards', tags=["flashcards"])

class FlashCardRequest(BaseModel):
    topic: str = Field(..., min_lenght=2, max_length=100)
    count: int = Field(default=3, ge=1, le=10)
    
class Flashcard(BaseModel):
    front: str
    back: str
    
class FlashcardResponse(BaseModel):
    topic: str
    flashcards: list[Flashcard]
    
    
@router.post("", response_model=FlashcardResponse)
def flash_cards(request: FlashCardRequest):
    prompt = f"""
    Create {request.count} flashcards for the topic: {request.topic}
    The flashcards should be in valid JSON format like this:
    [{{
        "front": "Question for the flashcard",
        "back": "Answer for the flashcard"
    }},
    {{
        "front": "Another question",
        "back": "Another answer"
    }}]
    """
    try:
        # call Gemini
        result = llm_client(prompt)
        
        # Extract generated text
        answer = result["answer"]
        
        # Remove markdown code fences if gemini add them
        answer = answer.strip()
        
        if answer.startswith("```"):
            answer = answer.split("\n", 1)[1]
            answer = answer.rsplit("```", 1)[0].strip()
            
        # Convert JSON string to Python List
        flashcards = json.loads(answer)
        
        # Validate the generated flashcards
        flashcards = [
            Flashcard(**card) for card in flashcards
        ]
        return FlashcardResponse(
            topic=request.topic,
            flashcards=flashcards
        )
        
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
        print(f"Flashcard parsing error: {e}")
        raise HTTPException(
            status_code=500,
            detail= "Failed to process generated flashcards"
        )
        
    except Exception as e:
        print(f"Flashcard generation error: {e}")
        raise HTTPException(
            status_code=500,
            detail= "Failed to generate flashcards"
        )