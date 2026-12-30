from pydantic_ai.exceptions import ModelHTTPError, UnexpectedModelBehavior

from app.agent import create_agent
from app.config import check_api_key


def main() -> None:
    check_api_key()
    agent = create_agent()
    print("AI Study Helper. Type 'exit' to quit.")

    while True:
        query = input("\nYour question: ").strip()
        if query.lower() == "exit":
            break
        if not query:
            print("Please type a question.")
            continue

        try:
            result = agent.run_sync(query)
            print(result.output.model_dump_json(indent=2))
        except ModelHTTPError as error:
            print(f"API error {error.status_code}: {error.body}")
        except UnexpectedModelBehavior as error:
            print(f"The AI did not return valid data: {error}")
        except Exception as error:
            print(f"Something went wrong: {error}")


if __name__ == "__main__":
    main()
