import os
import json
from openai import OpenAI

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "config.json")

with open(CONFIG_PATH) as f:
    config = json.load(f)

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("OPENAI_API_KEY not set")

client = OpenAI(
    base_url=config["base_url"],
    api_key=api_key
)

def generate_answer(question, context_chunks=None):
    if context_chunks:
        context = "\n\n".join(context_chunks)
        prompt = f"""
You are BDUBot, Bharathidasan University assistant.

Answer using the context below. If unknown, say so.

Context:
{context}

Question:
{question}
"""
    else:
        prompt = f"You are a friendly university assistant. User says: {question}"

    response = client.chat.completions.create(
        model=config["model"],
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4,
        max_tokens=1024
    )
    return response.choices[0].message.content.strip()
