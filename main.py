import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

#get API key from .env
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("api key not found")

#set client
client = genai.Client(api_key=api_key)
model = "gemini-2.5-flash"

#allow user input
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
contents = args.user_prompt
verbose = args.verbose

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

for _ in range(20):
    #generate response
    client_response = client.models.generate_content(
        model=model,
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt)
        )
    if not client_response.usage_metadata:
        raise RuntimeError("no usage metadata found")
    
    #add client responses to message history
    if client_response.candidates:
        for candidate in client_response.candidates:
            messages.append(candidate.content)

    prompt_tokens = client_response.usage_metadata.prompt_token_count
    response_tokens = client_response.usage_metadata.candidates_token_count

    #handle output
    if verbose:
        print(f"User prompt: {contents}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")
    if client_response.function_calls:
        function_call_responses = []
        for call in client_response.function_calls:
            function_call_result = call_function(call)
            if not function_call_result.parts:
                raise Exception("Error: Function call parts empty")
            if not function_call_result.parts[0].function_response:
                raise Exception("Error: no function response in function call parts")
            if not function_call_result.parts[0].function_response.response:
                raise Exception("Error: no function result in function response in function call parts")
            function_call_responses.append(function_call_result.parts[0])
        if verbose:
            print(f" -> {function_call_result.parts[0].function_response.response}")
        
        messages.append(types.Content(role="user", parts=function_call_responses))
        
        if _ == 20:
            print("Error: Client took too many iterations to complete response.")
            exit(1)
    else:
        print("Response:")
        print(client_response.text)
        break
        