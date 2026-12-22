import anthropic
from dotenv import load_dotenv

load_dotenv()  # reads your key from .env
client = anthropic.Anthropic()

reply = client.messages.create(
    model="claude-haiku-5-5",  # cheapest model
    max_tokens=1000,  # limits the reply's cost
    messages=[{"role": "user", "content": "In one sentence, what is a three-way match?"}],
)

for block in reply.content:  # a reply can have several blocks
    if block.type == "text":
        print(block.text)