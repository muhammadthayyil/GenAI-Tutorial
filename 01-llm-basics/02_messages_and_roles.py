"""
02 · Messages and roles
=======================
An LLM call is STATELESS: the model only knows what you send it *this* request.
A conversation is just a growing LIST of messages, each tagged with a role:

  - system    : instructions that shape behavior (tone, rules, persona)
  - user      : what the human says
  - assistant : what the model said before (you send it back to give it "memory")

Run it (from the repo root):
    python 01-llm-basics/02_messages_and_roles.py
"""

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

# `conversation` is the running list of messages. The system message at the top
# sets the "rules of the game" for the whole conversation.
conversation = [
    {"role": "system", "content": "You are a terse assistant. Answer in 10 words or fewer."},
    {"role": "user", "content": "What is the capital of France?"},
]

first_response = client.chat.completions.create(model="gpt-4o-mini", messages=conversation)
assistant_reply = first_response.choices[0].message.content
print("Assistant:", assistant_reply)

# To CONTINUE the conversation, append the assistant's reply, then the next user
# turn, and send the WHOLE list again. Re-sending the history is how the model
# "remembers" what was already said.
conversation.append({"role": "assistant", "content": assistant_reply})
conversation.append({"role": "user", "content": "And its population?"})

followup_response = client.chat.completions.create(model="gpt-4o-mini", messages=conversation)
followup_reply = followup_response.choices[0].message.content
print("Assistant:", followup_reply)

# Try it: comment out the system message and watch the answers get chattier.
