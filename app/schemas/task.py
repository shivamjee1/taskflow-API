from pydantic import BaseModel, Field
from typing import Optional


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(
        default=None,
        max_length=500
    )
    priority: str = Field(..., min_length=1, max_length=20)
    category_id: Optional[int] = Field(
        default=None,
        gt=0
    )

    
class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    priority: str
    status: str

    class Config:
        from_attributes = True
