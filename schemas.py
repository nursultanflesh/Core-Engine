from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class TaskSchema(BaseModel):
    id: int
    title: str = Field(..., min_length=3, max_length=100)
    description: Optional[str] = None
    status: str = "pending"
    created_at: datetime = Field(default_factory=datetime.now)

    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "title": "Database Optimization",
                "description": "Refactor SQL queries for better performance",
                "status": "in-progress"
            }
        }
