from openai import OpenAI
import os

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("OPENAI_API_KEY")
)

response = client.chat.completions.create(
    model="moonshotai/kimi-k2-instruct-0905",
    messages=[{"role": "user", "content": "Hello! Is my API key working?"}],
    max_tokens=50
)

print("API KEY WORKING ✅")
print(response.choices[0].message.content)
