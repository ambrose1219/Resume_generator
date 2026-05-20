from dataclasses import dataclass, field
from typing import List

@dataclass
class Personal_info:
    name: str = ""
    location: str = ""
    email: str = ""
    phone: str = ""
    linkedIn: str = ""
    github: str = ""
    portfolio: str = ""
    summary: str = ""

@dataclass
class Education:
    degree: str = ""
    institution: str = ""
    graduation_year: str = ""
    gpa: str = ""
    wam: str = ""
    relevant_courses: List[str] = field(default_factory=list)

@dataclass 
class WorkExperience:
    job_title: str = ""
    company: str = ""
    period: str = ""
    responsibilities: List[str] = field(default_factory=list)
    summary: str = ""

@dataclass
class Certification:
    name: str = ""
    institution: str = ""
    date: str = ""
    detail: str = ""

@dataclass
class Project:
    name: str = ""
    description: str = ""
    link: str = ""
    technologies: List[str] = field(default_factory=list)

@dataclass
class Achievement:
    title: str = ""
    date: str = ""
    description: str = ""

@dataclass
class Resume:
    personal_info: Personal_info = field(default_factory=Personal_info)
    education: List[Education] = field(default_factory=list)
    work_experience: List[WorkExperience] = field(default_factory=list)
    skills: list = field(default_factory=list)
    certifications: List[Certification] = field(default_factory=list)
    projects: List[Project] = field(default_factory=list)  
    achievements: List[Achievement] = field(default_factory=list) 