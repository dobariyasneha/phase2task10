from pydantic_ai import Agent

from app.config import MODEL_NAME
from app.schemas import StudyAnswer


def create_agent() -> Agent[None, StudyAnswer]:
    return Agent(
        MODEL_NAME,
        output_type=StudyAnswer,
        instructions=(
            "You are a friendly programming teacher. "
            "Answer in simple English for a beginner."
        ),
    )
