from pydantic import BaseModel
from typing import List


class ResumeReport(BaseModel):

    executive_summary: str

    ats_score: int

    resume_similarity: str

    strengths: List[str]

    weaknesses: List[str]

    missing_skills: List[str]

    suggested_projects: List[str]

    certifications: List[str]

    improvements: List[str]

    recommendation: str