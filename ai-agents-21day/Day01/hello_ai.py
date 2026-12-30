import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv("Day01/.env")

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)

response = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[{"role": "user", "content": "Write a poem about rain."}],
)

print(response.choices[0].message.content)