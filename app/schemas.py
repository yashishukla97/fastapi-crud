from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional

class Issue_Status(str, Enum):
    open = "open"
    in_progress = "in_progress"
    closed = "closed"

class IssuePriority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"

class IssueCreate(BaseModel):
    title : str = Field(min_length=5, max_length=1000)
    description: str = Field(default="", max_length=1000)
    priority : IssuePriority = IssuePriority.medium

class IssueUpdate(BaseModel):
    title : Optional[str] = Field(default=None,max_length=100)
    description: Optional[str] = Field(default=None,max_length=1000)
    priority : Optional[IssuePriority] = None
    status: Optional[Issue_Status] = None

class IssueOut(BaseModel):
    id: str
    title: str
    description: str
    priority:   IssuePriority
    status: Issue_Status

