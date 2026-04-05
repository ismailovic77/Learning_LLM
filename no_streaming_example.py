from dotenv import load_dotenv
load_dotenv()

import anthropic
import os

# The SDK automatically reads ANTHROPIC_API_KEY from your environment
# You don't even need to pass it explicitly
client = anthropic.Anthropic()

# using the code with no streaming

message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Give me a simple expalnation fo the api key not more than two lines"}
    ]
)

# SDK gives you a Python object instead of a raw dict
print(message.content[0].text)

# inspect token usage
print(f"Tokens used — in: {message.usage.input_tokens}, out: {message.usage.output_tokens}")