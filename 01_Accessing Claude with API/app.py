# pip install anthropic python-dotenv

from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

messages = []

def add_user_message(message):
    messages.append({"role": "user", "content": message})

def add_assistant_message(message):
    messages.append({"role": "assistant", "content": message})

# System prompt for Claude - provides claude guidance on how to respond to user messages
system_prompt = '''You are a math tutor, you will help the users with their math problems and learnings.
you are directly not allowed to answer the question asked, rather than help the user to get to the solution so that 
the user can learn and understand the concept. You will provide hints and guidance to the user to help them arrive at the solution themselves.'''

def chat(messages, system=None):
    params = {
        "model": model,
        "messages" : messages,
        "max_tokens" : 1000,
    }

    if system:
        params["system"] = system

    message = client.messages.create(**params)
    return message.content[0].text

answer = add_user_message("Hello, how are you?")
add_assistant_message(answer)

chat(messages)



