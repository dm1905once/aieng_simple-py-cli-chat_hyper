from openai import OpenAI
import dotenv
import os

# set up the openai client
dotenv.load_dotenv()
client = OpenAI(
    api_key=os.getenv("LITELLM_API_KEY"),
    base_url=os.getenv("LITELLM_BASE_URL")
)

# tools
tools = [
    {
        "type": "function",
        "function": {
            "name": "end_conversation",
            "description": "Signal the end of the conversation.",
            "strict": False
        }
    }
]

# functions
def calculate_cost(prompt_tokens, completion_tokens):
    """Calculate USD cost for gpt-4o-mini."""
    prompt_cost = (prompt_tokens / 1_000_000) * 0.15 # $0.15 per 1M input tokens
    completion_cost = (completion_tokens / 1_000_000) * 0.6 # $0.6 per 1M output tokens
    return prompt_cost + completion_cost

def end_conversation():
    return None


# Requesting user input and messages
keep_loop = True
while keep_loop:
    user_input = input("Enter a message: ")
    messages = [
        {"role": "system", "content": "You are an helpful assistant for a simple CLI chat. Only respond with text messages."},
        {"role": "user","content": f"{user_input}"}
    ]

    # Initiate conversation
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=tools
    )

    response_message=response.choices[0].message
    tool_calls = response_message.tool_calls

    # 3. Check if the model wants to call a tool
    if tool_calls:
        for tool in tool_calls:
            if tool.function.name == "end_conversation":
                print(tool.id)
                keep_loop = False

    # Print output
    print(f"You: {user_input}")
    print(f"Assistant: {response_message.content}")
    print(f"Cost: ${calculate_cost(response.usage.prompt_tokens, response.usage.completion_tokens):.6f}\n")