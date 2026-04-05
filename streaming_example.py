from dotenv import load_dotenv
load_dotenv()

import anthropic
import os

# The SDK automatically reads ANTHROPIC_API_KEY from your environment
# You don't even need to pass it explicitly
client = anthropic.Anthropic()

# using the code with streaming , words when they are generated in the api are sent in real time to the client
with client.messages.stream(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "A simple explanation of the api key in less than two lines"}
    ]
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
    
    final = stream.get_final_message()
    print(f"\nTokens used — in: {final.usage.input_tokens}, out: {final.usage.output_tokens}")

print()  # newline at the end