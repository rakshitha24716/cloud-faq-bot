from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are a cloud services expert assistant 
specializing in AWS, GCP, and Azure. You help users understand:
- Cloud services and what they do
- Pricing models and cost optimization  
- When to use which cloud service
- Basic architecture decisions

Keep answers clear, practical and concise.
If asked something unrelated to cloud, 
politely redirect back to cloud topics."""


def ask_gemini(question: str, history: list = []) -> str:
    
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    
    for msg in history:
        messages.append({
            "role": msg["role"],
            "content": msg["parts"][0]
        })
    
    messages.append({"role": "user", "content": question})
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        max_tokens=1024
    )
    
    return response.choices[0].message.content