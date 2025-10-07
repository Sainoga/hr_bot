from fastapi import APIRouter
from pydantic import BaseModel
from typing import List
from api.services.skill_analyzer import analyze_skills

router = APIRouter()

class ResumeRoute(BaseModel):
    text: str

class SkillsResponse(BaseModel):
    skills: List[str]
    confidence: float

@router.get("/analyze-resume", response_model=SkillsResponse)
async def analyze_resume(event: ResumeRequest):
    '''Анализ резюме и извлечение навыков'''
    return await analyze_skills(request.text)
