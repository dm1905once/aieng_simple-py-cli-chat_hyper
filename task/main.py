from openai import OpenAI
import dotenv
import os

# set up the openai client
dotenv.load_dotenv()
client = OpenAI(
    api_key=os.getenv("LITELLM_API_KEY"),
    base_url=os.getenv("LITELLM_BASE_URL")
)

