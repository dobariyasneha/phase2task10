# AI Study Helper

A Python app that answers programming questions as validated JSON.

## Technologies
- Python 3.13
- Pydantic AI
- Pydantic (structured output)
- Google Gemini
- uv

## How to run
1. Install the libraries: `uv sync`
2. Copy `.env.example` to `.env` and add your Google API key.
3. Start the app: `uv run python main.py`

## Output fields
topic, answer, key_points, difficulty, code_example

## Note
Validation checks the format of the answer, not whether the facts are correct.
