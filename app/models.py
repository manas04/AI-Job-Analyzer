from pydantic import BaseModel, Field
from typing import List

class JobAnalysis(BaseModel):
    company:str
    role:str
    location:str | None = None
    fit_score: int =Field(ge=1, le=10)
    priority:str
    should_apply:bool
    sponsorship_risk:str
    top_skills:List[str]
    missing_skills:List[str]
    recommended_resume:str
    reasoning: str

class TailoredOutput(BaseModel):
    professional_summary: str
    rewritten_bulltes:List[str]
    recruiter_message:str
    referral_message:str
    why_this_role:str
    
