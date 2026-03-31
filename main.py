import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import call_function
from config import MAX_ITERS
from prompts import system_prompt
from call_function import available_functions, call_function
import argparse
import sys



def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("GENMINI API KEY environment variable is not found")

    user_prompt = args.user_prompt
    verbose = args.verbose

    if verbose:
        print(f"User prompt: {user_prompt}\n")

    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]
    client = genai.Client(api_key=api_key)
    for _ in range(MAX_ITERS):
        try:
            response = generate_content(client, messages, verbose)
            if response:
                print("Response:")
                print(response)
                return
        except Exception as e:
            print(f"Error getting the answer: {e}")
    print(f"Reached maximum iterations of {MAX_ITERS}")
    sys.exit(1)



def generate_content(client, messages, verbose):
    for _ in range(10):
        response = client.models.generate_content(model="gemini-2.5-flash", contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0))

        if response is None:
            raise RuntimeError("API request is failing")

        prompt_token_count = response.usage_metadata.prompt_token_count
        response_token_count = response.usage_metadata.candidates_token_count

        candidates = response.candidates
        if candidates:
            for candidate in candidates:
                messages.append(candidate.content)

        function_calls = response.function_calls

        # End the loop if there is no more function call!
        if not function_calls:
            return response.text

        function_results = []
        for function_call in function_calls:
            function_result = call_function(function_call, verbose)


            if (not function_result.parts or
                not function_result.parts[0].function_response or
                not function_result.parts[0].function_response.response):
                raise Exception(f"Error: failing to call function {function_call.name}")

            if verbose:
                print(f"-> {function_result.parts[0].function_response.response}")

            function_results.append(function_result.parts[0])

        messages.append(types.Content(role="user", parts=function_results))

        if verbose:
            print(f"Prompt tokens: {prompt_token_count}")
            print(f"Response tokens: {response_token_count}")

    sys.exit(1)


if __name__ == "__main__":
    main()
