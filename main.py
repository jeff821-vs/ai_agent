import os
import argparse
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API Key environment variable not set. Check your env file!")
    
    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="ChatterBot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]


    for _ in range(20):
        response = client.models.generate_content(model="gemini-2.5-flash", contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate)

        response_function = response.function_calls
        verbose = args.verbose
        if not response.usage_metadata:
            raise RuntimeError("Failed Gemini API request!")
        
        if verbose:
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            print("----------")

        if not response_function:
            print("Response:")
            print(response.text)
            return

        function_result_list = []
        for function_call in response_function:
            result = call_function(function_call, verbose)
            function_result = result.parts[0].function_response
            if (
                not result.parts
                or not function_result
                or not function_result.response
            ):
                raise RuntimeError("Error: Empty function response")
            if verbose:
                print(f"-> {function_result.response}")
            function_result_list.append(result.parts[0])
            messages.append(types.Content(role="user", parts=function_result_list))

    print("Error: No response was found, ending program.")
    sys.exit(1)


if __name__ == "__main__":
    main()
