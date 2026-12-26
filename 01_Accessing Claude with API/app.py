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

''' Temperature - decimal value between 0 and 1. decides exact distribution of probabilities in model prediction
0 -> deterministic output as you increase temperature the more creative the output is'''


def chat(messages, system=None, temperature=1.0):
    params = {
        "model": model,
        "messages" : messages,
        "max_tokens" : 1000,
        "temperature": temperature,
    }

    if system:
        params["system"] = system

    message = client.messages.create(**params)
    return message.content[0].text

answer = add_user_message("Hello, how are you?")
add_assistant_message(answer)

chat(messages)

''' Response streaming - currently the typical req, response desgin time could take 10-30s to generate full response
so to solve this we use 'Streaming' -> claude will immediately send response(stream of events), which can be eventually displayed to the user. note: all event are parts of a single request.
RawMessageStartEvent -> a new msg being sent, RawContentBlockStartEvent -> start of new block, RawContentBlockDeltaEvent -> Chunk related to the latest content block that was started. etc etc 
'''

# messages = []
# add_user_message(messages, "Write a 1 sentence desc of a fake db")

# with client.messages.stream(
#     model=model,
#     max_tokens=1000,
#     messages=messages
# ) as stream:
#     for text in stream.text_stream:
#         # print(text, end="")
#         pass

# db.insert(stream.get_final_message())

# "```json"
# stop_sequences= [" ``` "]
