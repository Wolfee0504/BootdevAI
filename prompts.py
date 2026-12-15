
####        System Prompt       ###
# We'll start hooking up the agentic tools soon, I promise – but first, let's talk about a "system prompt." The "system prompt," for most AI APIs, is a special prompt that goes at the beginning of the conversation that carries more weight than a typical user prompt.
# The system prompt sets the tone for the conversation, and can be used to:
# Set the personality of the AI
# Give instructions on how to behave
# Provide context for the conversation
# Set the "rules" for the conversation (in theory; LLMs still hallucinate and screw up, and users are often able to "get around" the rules if they try hard enough)

import os

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a single function call. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files


All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

