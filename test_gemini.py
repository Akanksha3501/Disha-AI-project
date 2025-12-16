import os
import google.generativeai as genai

# Read API key from environment
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY not set")

# Configure Gemini
genai.configure(api_key=API_KEY)

# -----------------------------
# SELECT MODEL EXPLICITLY
# -----------------------------
MODEL_NAME = "gemini-pro"   # <-- THIS decides the model

print(f"Using Gemini model: {MODEL_NAME}")

model = genai.GenerativeModel(MODEL_NAME)

response = model.generate_content(
    "Say hello and tell me which Gemini model you are."
)

print("\nGemini Response:\n")
print(response.text)
