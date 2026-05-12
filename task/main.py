from openai import OpenAI
import dotenv
import os

# set up the openai client
dotenv.load_dotenv()
client = OpenAI(
    api_key=os.getenv("LITELLM_API_KEY"),
    base_url=os.getenv("LITELLM_BASE_URL")
)

# Initiate conversation
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are an helpful assistant for a simple CLI chat. Only respond with text messages. Get creative with the answers!."},
        {"role": "user", "content": "What are you?"}
    ],
)

print(response.choices[0].message.content)