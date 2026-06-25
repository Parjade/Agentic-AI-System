from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("❌ ERROR: GROQ_API_KEY not found")
    exit()

print("✅ API Key Loaded")

client = Groq(api_key=api_key)

try:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # ✅ FIXED MODEL
        messages=[
            {"role": "user", "content": "Say hello like an AI assistant"}
        ]
    )

    print("\n✅ RESPONSE:")
    print(response.choices[0].message.content)

except Exception as e:
    print("\n❌ API ERROR:")
    print(e)