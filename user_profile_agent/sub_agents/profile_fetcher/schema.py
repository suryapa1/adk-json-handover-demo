"""Pydantic schema for user profile structured output."""

from pydantic import BaseModel, Field
from typing import List, Optional


class UserProfile(BaseModel):
    """User profile information returned as structured JSON."""
    
    user_id: str = Field(description="Unique user identifier")
    name: str = Field(description="Full name of the user")
    email: str = Field(description="Email address")
    role: str = Field(description="User role (e.g., admin, user, manager)")
    department: str = Field(description="Department name")
    skills: List[str] = Field(description="List of user skills")
    projects: List[str] = Field(description="List of current projects")
    status: str = Field(description="Account status (active, inactive, suspended)")
    joined_date: str = Field(description="Date when user joined (YYYY-MM-DD format)")
    last_login: Optional[str] = Field(
        default=None, 
        description="Last login timestamp (ISO format)"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "U12345",
                "name": "John Doe",
                "email": "john.doe@example.com",
                "role": "Senior Developer",
                "department": "Engineering",
                "skills": ["Python", "Machine Learning", "Cloud Architecture"],
                "projects": ["Project Alpha", "AI Initiative"],
                "status": "active",
                "joined_date": "2023-01-15",
                "last_login": "2025-10-02T10:30:00Z"
            }
        }
