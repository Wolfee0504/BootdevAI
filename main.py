### Creating the API Key ###

import os
from dotenv import load_dotenv
from prompts import system_prompt
from call_function import available_functions
import json
from call_function import call_function
import sys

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
     {"role": "system", "content": system_prompt},
     {"role": "user", "content": args.user_prompt},
]

count=0
for _ in range(21):
     count+=1
     if count == 21:
               print ("Maximum iteration reached.")
               sys.exit(1)
     response = client.chat.completions.create(
          model="openrouter/free",
          messages=messages,
          tools=available_functions,
          temperature=0,
     )
     
     

### Writing out the token number ###
     if args.verbose is True:
          if response.usage is not None:
          #print(f"User prompt: {args.user_prompt}")
               print(f"Prompt tokens: {response.usage.prompt_tokens}")
               print(f"Response tokens: {response.usage.completion_tokens}")
          else:
               raise RuntimeError("Elkúúúúrtad a tokenszámjelzőt!!! Valszeg nincs meg az usage(None)")

     message = response.choices[0].message
     messages.append(message)


     if message.tool_calls:
     
     
          for tool_call in message.tool_calls:
               #print(tool_call)
               function_args = json.loads(tool_call.function.arguments or {})
               result_message= call_function(tool_call)
               messages.append(result_message)
               if result_message["content"] == None:
                    raise Exception ("üres ez a szar")
               if args.verbose == True:
                    print(f"-> {result_message['content']}")
          

         # print (f"Calling function: {tool_call.function.name}({function_args})")
     else:
          print(message.content)
          break
          









def main():
    print("Hello from bootdevai!")


if __name__ == "__main__":
    main()
