from pydantic import BaseModel, field_validator
from typing import Literal

class JdPoints(BaseModel):
    label: str
    kind: Literal["skill", "language", "tool", "vague", "soft", "years"]
    any_of: list[str]
    min_years: float | None = None
    evidence_quote: str = ""

    @field_validator("any_of")
    @classmethod
    def not_empty(cls, value: list[str]) -> list[str]:
        if not any(item.strip() for item in value):
            raise ValueError("any_of needs at least one item")
        return value

class JdExtraction(BaseModel):
    compulsory: list[JdPoints] = []
    optional: list[JdPoints] = []


class VagueMatch(BaseModel):
    label: str
    bullet_ids: list[str] = []

class SkillMatch(BaseModel):
    source: Literal["summary", "coursework", "skills_list", "project", "job"]
    evidence_text: str
    entry_index: int | None = None
    has_result: bool = False
    has_link: bool = False

class ListSkillMatch(BaseModel):
    skill: str 
    evidence: list[SkillMatch] = []


class GapExplanation(BaseModel):
    skill: str
    explanation: str = ""