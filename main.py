### Creating the API Key ###

import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
	raise RuntimeError("Elbasztál valamit az api kulccsal. Nézd meg újra a PythonAIs lecke elejét bootdev-en.")

### Making it possible to prompt into the CLI ###

import argparse

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`

### Creating the connection ###
from openai import OpenAI

client = OpenAI(
	base_url="https://openrouter.ai/api/v1",
	api_key=api_key,
)

messages = [
    {"role": "user", "content": args.user_prompt},
]



response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
)

### Writing out the token number ###
if args.verbose is True:
     if response.usage is not None:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
     else:
        raise RuntimeError("Elkúúúúrtad a tokenszámjelzőt!!! Valszeg nincs meg az usage(None)")

print(response.choices[0].message.content)









def main():
    print("Hello from bootdevai!")


if __name__ == "__main__":
    main()
