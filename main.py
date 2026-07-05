import os
import argparse 
from dotenv import load_dotenv
from openai import OpenAI
from prompt import system_prompt
from call_function import available_functions
from functions.call_function import call_function
import json

def main() -> None:
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to the LLM")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY environment variable not set")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")

    success = False
    for _ in range(20):
        result_no_messages = generate_content(client, messages, args.verbose)
        if result_no_messages:
            print(result_no_messages)
            success = True
            break

    if not success:
        print("Error: Maximum iterations reached without a final answer.")
        exit(1)


def generate_content(client: OpenAI, messages: list, verbose: bool) -> str:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )
    if not response.usage:
        raise RuntimeError("API response appears to be malformed")


    message = response.choices[0].message
    messages.append(message)
    if message.tool_calls is not None:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, verbose)
            if not result_message["content"]:
                raise Exception("content key is empty")
            if verbose:
                print(f"-> {result_message['content']}")
            messages.append(result_message)
    else:
        return message.content
    






if __name__ == "__main__":
    main()
