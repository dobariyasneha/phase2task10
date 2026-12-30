from typing import Literal

from pydantic import BaseModel, Field


class StudyAnswer(BaseModel):
    topic: str = Field(description="Main topic of the question")
    answer: str = Field(description="Simple explanation for a beginner")
    key_points: list[str] = Field(min_length=2, max_length=5)
    difficulty: Literal["beginner", "intermediate", "advanced"]
    code_example: str | None = Field(
        default=None, description="Short code example, if useful"
    )
