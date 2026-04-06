from dotenv import load_dotenv
load_dotenv()

import anthropic
import os

# The SDK automatically reads ANTHROPIC_API_KEY from your environment
# You don't even need to pass it explicitly
client = anthropic.Anthropic()

# using the code with no streaming
response = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=1024,
    system="You are a helpful assistant.",  # system is separate
    messages=[
        {"role": "user", "content": "My name is Ismail"},
        {"role": "assistant", "content": "Nice to meet you Ismail!"},
        {"role": "user", "content": "What is my name?"},  # Claude will know
        {"role": "assistant", "content": "Your name is Ismail. You told me that at the beginning of our conversation"},
        {"role": "user", "content": "My last name is Yahyoui , could you tell me what is my last name"}
    ]
)

# SDK gives you a Python object instead of a raw dict
print(response.content[0].text)