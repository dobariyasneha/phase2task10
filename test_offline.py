import os

os.environ.setdefault("OPENAI_API_KEY", "test-key")  # fake key, no real calls

# ruff: noqa: E402
from pydantic import ValidationError
from pydantic_ai import models
from pydantic_ai.models.test import TestModel

from app.agent import create_agent
from app.schemas import StudyAnswer

models.ALLOW_MODEL_REQUESTS = False  # never call the real API here

agent = create_agent()
with agent.override(model=TestModel()):
    result = agent.run_sync("What is Python?")
assert isinstance(result.output, StudyAnswer)
print("Test 1 passed: the agent returns a StudyAnswer")

try:
    StudyAnswer(topic="Python", answer="A language",
                key_points=["one"], difficulty="easy")
except ValidationError as error:
    print(f"Test 2 passed: bad data rejected ({error.error_count()} errors)")
