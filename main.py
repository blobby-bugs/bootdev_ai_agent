import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions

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
parser.add_argument("--verbose", action = "store_true", help="Enable verbose output")
args = parser.parse_args()
contents = args.user_prompt
verbose = args.verbose

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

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
prompt_tokens = client_response.usage_metadata.prompt_token_count
response_tokens = client_response.usage_metadata.candidates_token_count

#print output
if verbose:
    print(f"User prompt: {contents}")
    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Response tokens: {response_tokens}")
if client_response.function_calls:
    for call in client_response.function_calls:
        print(f"Calling function: {call.name}({call.args})")
else:
    print("Response:")
    print(client_response.text)