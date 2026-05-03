import json
import os
import time
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

data_file_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'election_data.json')

with open(data_file_path) as f:
    data = json.load(f)

print("NEW HYBRID CODE LOADED")
GROQ_KEY = os.getenv("GROQ_API_KEY")
print("GROQ KEY:", GROQ_KEY)
print("KEY LENGTH:", len(GROQ_KEY) if GROQ_KEY else "NO KEY")

client = Groq(api_key=GROQ_KEY) if GROQ_KEY else None

SYSTEM_PROMPT = """You are an election education assistant.
- Be neutral and non-partisan.
- Explain in simple steps.
- Prefer bullet points or numbered steps.
- If the question is unrelated, gently redirect to election topics."""

def normalize_ai(text):
    lines = text.strip().split("\n")
    lines = [l.strip() for l in lines if l.strip()]
    return lines[:8]

def ai_response(message):
    print("CALLING GROQ API...")
    if not client:
        return [
            "🤖 I didn’t fully understand that 🤔",
            "Did you mean:",
            "• Registration",
            "• Voting",
            "• Timeline"
        ]
    for _ in range(2):
        try:
            completion = client.chat.completions.create(
                model="llama3-8b-8192",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": message}
                ],
                max_tokens=200,
                timeout=5
            )
            print("AI CALLED SUCCESSFULLY")
            normalized = normalize_ai(completion.choices[0].message.content)
            return ["🤖 " + line for line in normalized] if normalized else ["🤖 Please clarify your question."]
        except Exception as e:
            print("AI ERROR:", e)
            time.sleep(0.5)
            
    return ["🤖 AI is temporarily unavailable. Try asking about registration, voting, or timeline."]

def get_response(message):
    message_lower = message.lower().strip()

    if any(q in message_lower for q in ["why", "how", "what", "explain", "who"]):
        ai_res = ai_response(message)
        if ai_res:
            return ai_res

    if message_lower in ["start", "hello", "hi", "help", ""]:
        return [
            "🤖 Welcome 👋",
            "I will guide you step-by-step.",
            "",
            "👉 Choose an option below:",
            "• Registration",
            "• Voting",
            "• Timeline"
        ]

    intents = {
        "registration": ["register", "signup", "enroll"],
        "voting": ["vote process", "how to vote"],
        "timeline": ["timeline", "schedule", "phases"]
    }

    for intent, keywords in intents.items():
        if any(word in message_lower for word in keywords):
            response = format_steps(data[intent])
            response.append("")
            response.append("➡️ Try: 'Show timeline' or 'How do I register?'")
            return response

    ai_res = ai_response(message)
    if ai_res:
        return ai_res

    return ["I can help with elections. Try asking a question."]

def format_steps(section):
    response = [f"🤖 📌 {section['title']}:\n"]
    for i, step in enumerate(section['steps']):
        response.append(f"👉 Step {i+1}: {step}")
    return response
