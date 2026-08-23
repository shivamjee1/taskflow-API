from pydantic import BaseModel,Field
from typing import Optional


class ExpenseCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    amount: float = Field(..., gt=0)
    description: Optional[str] = Field(
        default=None,
        max_length=255
    )
    category_id: Optional[int] = Field(
        default=None,
        gt=0
    )

class ExpenseResponse(BaseModel):
    id: int
    title: str
    amount: float
    description: Optional[str]
    user_id: int
    category_id: Optional[int]

    class Config:
        from_attributes = True