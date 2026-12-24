import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletion, ChatCompletionMessageParam


def main():
    parser = argparse.ArgumentParser(
        description="Send a prompt to the OpenRouter model"
    )
    parser.add_argument("user_prompt", type=str, help="Prompt to send to the model")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("OPENROUTER_API_KEY environment variable not set")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    messages: list[ChatCompletionMessageParam] = [
        {"role": "user", "content": args.user_prompt},
    ]
    response = generate_content(client, messages)
    if response.usage is None:
        raise RuntimeError("API response did not include token usage metadata.")
    print(f"Prompt tokens: {response.usage.prompt_tokens}")
    print(f"Response tokens: {response.usage.completion_tokens}")
    print("Response:")
    print(response.choices[0].message.content)


def generate_content(
    client: OpenAI,
    messages: list[ChatCompletionMessageParam],
) -> ChatCompletion:
    return client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )


if __name__ == "__main__":
    main()
