import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import *
from call_function import *

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("API key not found.")

parser = argparse.ArgumentParser(description="Gemini Chatbot")
parser.add_argument("user_prompt", type=str, help="Prompt to send to Gemini")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

client = genai.Client(api_key=api_key)


messages = [
    types.Content(
        role="user",
        parts=[types.Part(text=args.user_prompt)]
    )
]

for iteration in range(20):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt
        )
    )

    if response.usage_metadata is None:
        raise RuntimeError("Usage metadata not found.")

    if args.verbose:
        print(f"\nIteration {iteration+1}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)

    if response.function_calls:
        function_responses = []
        for function_call in response.function_calls:
            print(f"- Calling function: {function_call.name}")
            function_call_result = call_function(function_call, verbose=args.verbose)

            if not function_call_result.parts:
                raise RuntimeError("Function result has empty .parts list.")

            first_part = function_call_result.parts[0]
            if first_part.function_response is None or first_part.function_response.response is None:
                raise RuntimeError("Invalid function response.")

            function_responses.append(first_part)

            if args.verbose:
                print(f"-> {first_part.function_response.response}")

        messages.append(types.Content(role="user", parts=function_responses))

    else:
        print("\nFinal response:")
        print(response.text)
        break
else:
    print("Error: Max iterations reached without final response.")
    exit(1)