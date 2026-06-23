from fastapi import FastAPI, Request
from groq import Groq
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# 1) Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 2) httpSMS config
PHONE_API = "https://api.httpsms.com/v1/messages/send"
HTTPSMS_API_KEY = os.getenv("HTTPSMS_API_KEY")
FROM_NUMBER = os.getenv("FROM_NUMBER")

# 3) Simple cache to track processed messages
processed_messages = set()  # Store message IDs to avoid duplicates


@app.post("/sms/incoming")
async def sms_webhook(request: Request):
    data = await request.json()
    print("INCOMING DATA:", data)

    try:
        inner = data.get("data", {})
        message_id = inner.get("message_id")  # Unique ID from httpSMS
        sender = inner.get("contact") or inner.get("from")
        text = inner.get("content")
    except Exception as e:
        print("Parse error:", e)
        return {"error": "bad format", "received": data}

    # ---- CHECK IF ALREADY PROCESSED ----
    if message_id in processed_messages:
        print(f"⚠️  DUPLICATE MESSAGE {message_id} - Ignoring")
        return {"status": "duplicate", "message_id": message_id}
    
    # Mark as processed
    processed_messages.add(message_id)
    
    # Clean old entries (keep last 1000 to prevent memory bloat)
    if len(processed_messages) > 1000:
        processed_messages.clear()

    if not sender or not text:
        return {"error": "Invalid format", "received": data}

    print(f"📩 New message from {sender}: {text}")

    # ---- 1. Ask Groq AI ----
    try:
        chat = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a helpful friendly SMS AI. Reply in ONE short sentence, max 140 characters."},
                {"role": "user", "content": text},
            ],
            max_tokens=60,  # Reduced to ensure shorter replies
            temperature=0.7,
        )
        ai_reply = chat.choices[0].message.content.strip()
        
        # Force single sentence by taking only first sentence
        ai_reply = ai_reply.split('.')[0] + '.'
        ai_reply = ai_reply[:160]  # SMS limit
        
    except Exception as e:
        print(f"❌ Groq error: {e}")
        ai_reply = "Sorry, temporarily unavailable."

    print(f"🤖 AI Reply: {ai_reply}")

    # ---- 2. Send reply back as SMS via httpSMS ----
    headers = {
        "x-api-key": HTTPSMS_API_KEY,
        "Accept": "application/json",
        "Content-Type": "application/json",
    }
    sms_body = {
        "content": ai_reply,
        "from": FROM_NUMBER,
        "to": sender,
    }
    
    r = requests.post(PHONE_API, json=sms_body, headers=headers, timeout=10)
    print(f"📤 SMS Response: {r.status_code}")
    
    if r.status_code in [200, 202]:
        print("✅ SMS sent successfully!")
    else:
        print(f"⚠️  Send failed: {r.text}")

    return {"status": "Message delivered", "ai_reply": ai_reply, "message_id": message_id}
print(os.getenv("GROQ_API_KEY"))