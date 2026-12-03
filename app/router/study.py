
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.services.ai import llm_client


router = APIRouter(
    prefix="/study",
    tags=["study"]
)


class StudyRequest(BaseModel):
    # text: str = Field(..., min_length=20, max_length=5000)
    # max_bullets: int = Field(default=4, ge=0, le=10)
      text: str
      max_bullets: int

class StudyResponse(BaseModel):
    answer: str
    model: str
    token_used: int


@router.post("", response_model=StudyResponse)
def create_case_study(request: StudyRequest):

    clean_text = request.text.strip()

    if not clean_text:
        raise HTTPException(
            status_code=400,
            detail="Course content cannot be empty."
        )

    prompt = f"""
    You are an experienced course instructor and case study developer.

    Your task is to create a practical case study based on
    the course content provided below.

    Follow these sections:

    1. COURSE OVERVIEW
       Identify the course subject and explain what it teaches.

    2. CASE STUDY TITLE
       Create an interesting and relevant title.

    3. BACKGROUND
       Introduce a realistic company, organisation or individual
       who needs to apply the knowledge from this course.

    4. THE PROBLEM
       Explain the challenge they are facing.

    5. OBJECTIVES
       Identify what they want to achieve.

    6. PRACTICAL APPLICATION
       Explain how the concepts from the course can solve the problem.
       Use practical examples where appropriate.

    7. IMPLEMENTATION
       Break the solution into clear steps.

    8. CHALLENGES AND SOLUTIONS
       Identify possible challenges and how to overcome them.

    9. EXPECTED OUTCOMES
       Explain the results the solution should achieve.
       Do not invent actual results.

    10. LESSONS LEARNED
        Highlight the most important lessons.

    11. KNOWLEDGE CHECK
        Create {request.max_bullets} questions to test the learner.

    Important instructions:
    - Base the case study on the submitted course content.
    - Use realistic examples.
    - Explain technical concepts in simple English.
    - Do not assume the learner has advanced knowledge.
    - Make the case study practical and educational.
    - Clearly distinguish hypothetical scenarios from real events.

    COURSE CONTENT:

    {clean_text}
    """

    result = llm_client(prompt)

    return StudyResponse(**result)
