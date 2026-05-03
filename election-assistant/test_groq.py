from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

print("Testing GROQ Key:", os.getenv("GROQ_API_KEY"))

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

res = client.chat.completions.create(
    model="llama3-8b-8192",
    messages=[{"role": "user", "content": "hello"}]
)

print("GROQ SUCCESS:", res.choices[0].message.content)
