import asyncio
import websockets
import os
from dotenv import load_dotenv
import google.generativeai as genai

# -------------------------------
# Load environment
# -------------------------------
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY missing")

genai.configure(api_key=API_KEY)

# -------------------------------
# Load SOP
# -------------------------------
def load_sop():
    with open("sops/financial_transaction.sop", "r") as f:
        return f.read()

SOP_TEXT = load_sop()

# -------------------------------
# AI Engine (STABLE MODEL)
# -------------------------------
def ai_engine(customer_message):
    try:
        model = genai.GenerativeModel("gemini-pro")  # ✅ STABLE

        prompt = f"""
You are an AI assistant helping a call center agent.

RULES:
- Follow SOP strictly
- Never ask OTP, PIN, password
- Guide agent, not customer
- Be empathetic and professional

SOP:
{SOP_TEXT}

Customer message:
"{customer_message}"

Give:
1. Apology + empathy
2. Questions agent should ask
3. Next steps
4. Reassurance
"""

        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"[AI ERROR] {e}"

# -------------------------------
# WebSocket server
# -------------------------------
clients = set()

async def handler(ws):
    clients.add(ws)
    print("Client connected")

    try:
        async for message in ws:
            print("Customer:", message)

            ai_reply = ai_engine(message)
            print("AI reply generated")

            for client in clients:
                if client != ws:
                    await client.send(ai_reply)

    finally:
        clients.remove(ws)
        print("Client disconnected")

async def main():
    async with websockets.serve(handler, "localhost", 8765):
        print("WebSocket server running on ws://localhost:8765")
        await asyncio.Future()

asyncio.run(main())
