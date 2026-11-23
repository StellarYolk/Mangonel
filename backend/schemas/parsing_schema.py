from typing import TypedDict, Annotated
from pydantic import BaseModel

class ResumeProperties(TypedDict):
    name: str
    phone_no: str
    email_id: str
    linkedin_url: str | None = None
    skills: list[str]
    experience: list[list[str, str, str, str]]
    projects: list[list[str, str, str]]