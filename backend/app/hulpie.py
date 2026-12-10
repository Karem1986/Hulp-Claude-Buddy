from dotenv import load_dotenv
import anthropic

# to read Anthropic's API KEY create we created on platform.claude
load_dotenv()

# Create client to pick up the key
client = anthropic.Anthropic()

# Send message to the client, Claude in our terminal acting as host

response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=1000,
    messages=[{"role": "user", "content": "First version of Hulpie. Do not write about Hulpie, this is a test to check if this code works."}],
)

for item in response.content:
    if item.type == "text":
        print(item.text)