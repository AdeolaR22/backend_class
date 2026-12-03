
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.services.ai import llm_client


router = APIRouter(
    prefix="/profession",
    tags=["profession"]
)


class ProfessionRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=2,
        max_length=5000
    )

    max_bullets: int = Field(
        default=5,
        ge=1,
        le=10
    )


class ProfessionResponse(BaseModel):
    answer: str
    model: str
    token_used: int


@router.post("", response_model=ProfessionResponse)
def create_professional_roadmap(request: ProfessionRequest):

    clean_text = request.text.strip()

    if not clean_text:
        raise HTTPException(
            status_code=400,
            detail="Profession cannot be empty."
        )

    prompt = f"""
    You are an experienced career development advisor,
    professional instructor and industry expert.

    Your task is to create a comprehensive roadmap
    for someone who wants to become a professional
    in the profession provided below.

    Create a practical learning roadmap covering
    the journey from beginner to professional level.

    Follow these sections:

    1. PROFESSION OVERVIEW
       Explain what the profession involves and
       the responsibilities of someone in this career.

    2. REQUIRED SKILLS
       Identify the technical skills, soft skills
       and industry knowledge required.

    3. LEARNING ROADMAP
       Divide the journey into stages:
       - Beginner
       - Intermediate
       - Advanced
       - Professional

    4. TOOLS AND TECHNOLOGIES
       Recommend important tools, software,
       technologies and platforms.

    5. LEARNING RESOURCES
       Recommend relevant courses, books,
       documentation and tutorials.
       Do not invent URLs or claim links are verified.

    6. PRACTICAL EXPERIENCE
       Recommend practical exercises, projects
       and real-world experience.

    7. PORTFOLIO DEVELOPMENT
       Explain how the learner can demonstrate
       their skills to employers or clients.

    8. CERTIFICATIONS
       Recommend relevant industry certifications
       where appropriate.

    9. CAREER OPPORTUNITIES
       Explain possible job roles and career paths.

    10. PROFESSIONAL READINESS
        Explain what the learner should demonstrate
        before considering themselves job-ready.

    11. ACTION PLAN
        Provide no more than {request.max_bullets}
        important actions for each learning stage.

    Important instructions:

    - Assume the learner is starting from beginner level
      unless their experience suggests otherwise.
    - Explain concepts using simple English.
    - Arrange topics in the correct learning order.
    - Avoid overwhelming the learner.
    - Include practical projects at each suitable stage.
    - Distinguish between becoming job-ready and
      becoming an experienced professional.
    - Do not promise unrealistic career timelines.
    - Make the roadmap practical and achievable.

    PROFESSION AND LEARNER INFORMATION:

    {clean_text}
    """

    result = llm_client(prompt)

    return ProfessionResponse(**result)
