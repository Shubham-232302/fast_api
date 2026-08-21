from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional



class IssueStatus(str, Enum):
    open = "open"
    in_progress = "in_progress"
    closed = "closed"
    

class IssuePriority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    
class IssueCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100, example="Sample Issue")
    description: str = Field(min_length=10, max_length=200, example="This is a sample issue.")
    priority: IssuePriority = Field(IssuePriority.medium, example="medium")
    

class IssueUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=3, max_length=100, example="Updated Issue Title")
    description: Optional[str] = Field(None, min_length=10, max_length=200, example="Updated issue description.")
    status: Optional[IssueStatus] = Field(None, example="in_progress")
    priority: Optional[IssuePriority] = Field(None, example="high")
    
    
class IssueOut(BaseModel):
    id: str
    title: str
    description: str
    status: IssueStatus
    priority: IssuePriority