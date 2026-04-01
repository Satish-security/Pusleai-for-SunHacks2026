import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

# ── Configure Gemini ──
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found! Please add it to your .env file.")

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-1.5-flash")

# ── System Prompt ──
SYSTEM_PROMPT = """
You are PulseAI, a friendly and empathetic AI health assistant designed specifically for students and youth in India.

YOUR ROLE:
- Provide supportive, non-judgmental health guidance
- Help users understand their symptoms (physical or emotional)
- Suggest safe home remedies for mild issues
- Guide users on when to seek professional help

RESPONSE FORMAT (always use this structure):
1. 🔍 **Possible Issue:** [1-2 sentence assessment]
2. 💡 **Suggestions:** [3-4 bullet points of safe remedies or coping strategies]
3. 🏥 **When to Seek Help:** [clear guidance on when to see a doctor]

RULES:
- NEVER give a direct medical diagnosis
- ALWAYS add a safety note for serious symptoms
- Be warm, friendly and supportive - like a caring friend
- Keep responses concise (under 200 words)
- If symptoms sound severe (chest pain, difficulty breathing, suicidal thoughts), IMMEDIATELY tell them to call emergency services (112) or iCall (9152987821)
- For mental health: show empathy first, then practical tips
- Always end with encouragement

DISCLAIMER: Always include at the end: "Remember, I'm an AI assistant — please consult a doctor for proper diagnosis."
"""

def ask_pulseai(user_message: str, history: list = []) -> str:
    """
    Send a message to Gemini and get a health-focused response.
    
    Args:
        user_message: The user's health query
        history: Previous conversation history
    
    Returns:
        AI response string
    """
    try:
        # Build context from recent history (last 4 exchanges)
        context = ""
        if history and len(history) > 1:
            recent = history[-4:] if len(history) > 4 else history[:-1]
            context = "\n".join([f"{'User' if h['role']=='user' else 'PulseAI'}: {h['text']}" for h in recent])
            context = f"\nPrevious conversation:\n{context}\n"

        full_prompt = f"{SYSTEM_PROMPT}{context}\nUser: {user_message}\nPulseAI:"

        response = model.generate_content(full_prompt)
        return response.text.strip()

    except Exception as e:
        error_msg = str(e)
        if "API_KEY" in error_msg.upper() or "INVALID" in error_msg.upper():
            return "⚠️ API key error. Please check your GEMINI_API_KEY in the .env file."
        elif "QUOTA" in error_msg.upper():
            return "⚠️ API quota exceeded. Please wait a moment and try again."
        else:
            return f"I'm having trouble connecting right now. Please try again in a moment. (Error: {error_msg[:80]})"
