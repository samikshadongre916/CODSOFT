
from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime, date
from typing import Literal


class TaskCreate(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(
        min_length=1,
        max_length=200
    )

    description: str | None = None

    due_date: date | None = None

    priority: Literal["low", "medium", "high"] = "medium"

    category: str | None = Field(
        default=None,
        max_length=100
    )


class TaskUpdate(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    title: str | None = Field(
        default=None,
        min_length=1,
        max_length=200
    )

    description: str | None = None

    is_completed: bool | None = None

    due_date: date | None = None

    priority: Literal["low", "medium", "high"] | None = None

    category: str | None = Field(
        default=None,
        max_length=100
    )


class TaskResponse(BaseModel):

    id: int
    title: str
    description: str | None
    is_completed: bool
    owner_id: int
    due_date: date | None
    priority: str
    category: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
