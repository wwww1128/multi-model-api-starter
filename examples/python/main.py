import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["API_KEY"],
    base_url=os.environ.get("API_BASE_URL", "https://api.openai.com/v1"),
)

# Change this one string to switch models. Names depend on your provider.
MODEL = os.environ.get("MODEL", "gpt-5")

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "user", "content": "Review this idea in 3 bullet points: using one API key to switch between LLMs by task."}
    ],
)

print(response.choices[0].message.content)
