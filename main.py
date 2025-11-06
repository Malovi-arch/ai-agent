import os
import sys

from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

from google import genai

client = genai.Client(api_key=api_key)

from google.genai import types

user_prompt = sys.argv[1]

messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]
response = client.models.generate_content(
    model="gemini-2.0-flash-001",
    contents=messages,
)
if len(sys.argv) < 2:
    print("No prompt provided")
    sys.exit(1)
if "--verbose" in sys.argv:
    print(f"User prompt: {sys.argv[1]}")
    print(response.text)
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
if "--verbose" not in sys.argv:
    print(response.text)