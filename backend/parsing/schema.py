from typing import List, Optional
from pydantic import BaseModel, Field


class Socials(BaseModel):
    linkedin: Optional[str] = None
    github: Optional[str] = None
    portfolio: Optional[str] = None
    others: List[str] = Field(default_factory=list)


class Skills(BaseModel):
    languages: List[str] = Field(default_factory=list)
    tools: List[str] = Field(default_factory=list)
    libraries: List[str] = Field(default_factory=list)


class WorkEntry(BaseModel):
    company: str
    duration: Optional[str] = Field(default=None, description='Date range like "May 2026 - Jul 2026" or "Apr 2025 - Present"')
    role: str
    desc: str


class EducationEntry(BaseModel):
    year: Optional[str] = Field(default=None, description='Graduation year or range, e.g. "2026" or "2026-2030"')
    degree: str
    institute: str
    grade: Optional[str] = Field(default=None, description='GPA, CPI, or percentage if listed')


class Links(BaseModel):
    github: Optional[str] = None
    linkedin: Optional[str] = None
    paper: Optional[str] = None
    certificate: Optional[str] = None
    others: List[str] = Field(default_factory=list)


class AchievementEntry(BaseModel):
    name: str
    desc: Optional[str] = None
    year: Optional[str] = None
    links: Links = Field(default_factory=Links)


class ProjectEntry(BaseModel):
    name: str
    desc: str
    year: Optional[str] = None
    links: Links = Field(default_factory=Links)
    stack: List[str] = Field(default_factory=list)


class PublishEntry(BaseModel):
    title: str
    desc: str
    year: Optional[str] = None
    authors: List[str] = Field(default_factory=list)
    links: Links = Field(default_factory=Links)
    stack: List[str] = Field(default_factory=list)


class Resume(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    socials: Socials = Field(default_factory=Socials)
    summary: Optional[str] = None
    skills: Skills = Field(default_factory=Skills)
    experience: List[WorkEntry] = Field(default_factory=list, description="Jobs, internships, and research roles")
    pors: List[WorkEntry] = Field(default_factory=list, description="Positions of responsibility, club or team leadership roles (not projects)")
    education: List[EducationEntry] = Field(default_factory=list)
    achievements: List[AchievementEntry] = Field(default_factory=list, description="Awards, scholarships, competition/olympiad ranks, exam ranks")
    projects: List[ProjectEntry] = Field(default_factory=list, description="Personal, academic, course, or open-source projects")
    publications: List[PublishEntry] = Field(default_factory=list)
    courses: List[str] = Field(default_factory=list)
