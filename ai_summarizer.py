import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("Missing OPENAI_API_KEY.")

client = OpenAI(api_key=api_key)

long_text = input("Paste the text you want summarized:\n\n")

resp = client.chat.completions.create(
    model="gpt-3.5-turbo",  
    messages=[
        {"role": "system", "content": "You are a helpful summarizer."},
        {"role": "user", "content": f"Summarize in 5 bullet points:\n\n{long_text}"}
    ],
    temperature=0.3,
)

print("\n Summary:\n", resp.choices[0].message.content)
