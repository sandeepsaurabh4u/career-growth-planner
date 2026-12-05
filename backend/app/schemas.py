from pydantic import BaseModel, Field
from typing import Any

class AnalysisRequest(BaseModel):
    resume_text: str = Field(min_length=30, max_length=50000)
    target_role: str = Field(min_length=2, max_length=100)
    current_salary_lpa: float | None = Field(default=None, ge=0, le=10000)
    experience_years: float | None = Field(default=None, ge=0, le=80)
    currency: str = "INR"

class AnalysisResponse(BaseModel):
    analysis_id: int | None = None
    candidate_profile: dict[str, Any]
    target_role: str
    match_score: int
    matched_skills: list[dict[str, Any]]
    partial_skills: list[dict[str, Any]]
    missing_skills: list[dict[str, Any]]
    roadmap: list[dict[str, Any]]
    salary_estimate: dict[str, Any]
    summary: str
    ai_powered: bool
