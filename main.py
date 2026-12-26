import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletion, ChatCompletionMessageParam

from call_function import available_functions, call_function
from config import MAX_ITERATIONS
from prompts import system_prompt


def main():
    """Run the command-line LLM client."""
    parser = argparse.ArgumentParser(
        description="Send a prompt to the OpenRouter model"
    )
    parser.add_argument("user_prompt", type=str, help="Prompt to send to the model")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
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
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")

    for _ in range(MAX_ITERATIONS):
        response = generate_content(client, messages)
        if response.usage is None:
            raise RuntimeError("API response did not include token usage metadata.")

        if args.verbose:
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
        message = response.choices[0].message
        messages.append(message.model_dump(exclude_none=True))
        if message.tool_calls:
            for tool_call in message.tool_calls:
                if tool_call.type != "function":
                    continue
                result_message = call_function(tool_call, args.verbose)
                if not result_message["content"]:
                    raise RuntimeError(
                        f"Function {tool_call.function.name!r} returned empty content"
                    )
                if args.verbose:
                    print(f"-> {result_message['content']}")
                messages.append(result_message)
        else:
            print("Response:")
            print(message.content)
            return

    print("Iteration limit reached")
    raise SystemExit(1)


def generate_content(
    client: OpenAI,
    messages: list[ChatCompletionMessageParam],
) -> ChatCompletion:
    """Request a completion from the configured model.

    Args:
        client: OpenAI-compatible client configured for OpenRouter.
        messages: Conversation messages to send to the model.

    Returns:
        The model's chat completion response.
    """
    return client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )


if __name__ == "__main__":
    main()
