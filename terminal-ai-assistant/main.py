import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from google.genai.chats import Chat


MODEL = "gemini-3.5-flash-lite"
SYSTEM_PROMPT = (
    "You are a helpful learning assistant. Explain concepts simply and clearly. "
    "Use short examples when they help. If you are unsure about a fact, say so "
    "and avoid inventing information."
)


def create_client() -> genai.Client:
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not api_key:
        print(
            "Error: GEMINI_API_KEY is missing. "
            "Add your key to the .env file, then run the program again."
        )
        sys.exit(1)

    return genai.Client(api_key=api_key)


def create_chat(client: genai.Client) -> Chat:
    return client.chats.create(
        model=MODEL,
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
    )


def ask(chat: Chat, question: str) -> None:
    response = chat.send_message(question)

    print(f"\nAssistant:\n{response.text}")
    print(f"\nModel: {response.model_version or MODEL}")

    usage = response.usage_metadata
    if usage:
        print(
            "Token usage: "
            f"{usage.total_token_count or 0} total "
            f"({usage.prompt_token_count or 0} input, "
            f"{usage.candidates_token_count or 0} output)"
        )


def main() -> None:
    client = create_client()
    chat = create_chat(client)
    print("Terminal AI Assistant")
    print(f"Model: {MODEL}")
    print("Type 'exit' or 'quit' to stop.\n")

    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if question.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:
            ask(chat, question)
        except errors.ClientError as error:
            error_details = error.details if isinstance(error.details, dict) else {}
            api_error = error_details.get("error", {})
            details = api_error.get("details", [])
            invalid_key = any(
                isinstance(detail, dict)
                and detail.get("reason") == "API_KEY_INVALID"
                for detail in details
            )

            if invalid_key or error.code in {401, 403}:
                print(
                    "Authentication error: GEMINI_API_KEY is not valid. "
                    "Create a key in Google AI Studio and replace the value "
                    "in .env."
                )
            elif error.code == 429:
                print(
                    "Rate limit error: the API is busy or your free-tier "
                    "quota is exhausted. Wait and try again."
                )
            else:
                print(f"Google AI Studio request error: {error}")
        except errors.ServerError as error:
            print(
                "Google AI Studio server error: the service may be temporarily "
                f"unavailable. ({error})"
            )
        except Exception as error:
            print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()
