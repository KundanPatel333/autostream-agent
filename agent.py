import json
import os
import google.generativeai as genai
from tools import mock_lead_capture

class AutoStreamAgent:
    def __init__(self):
        with open("rag_data.json") as f:
            self.data = json.load(f)

        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        self.model = genai.GenerativeModel("gemini-1.5-flash")

        self.memory = {}
        self.step = None

    def detect_intent(self, user_input):
        text = user_input.lower()

        # 🔥 HIGH INTENT FIRST (FIXED)
        if any(word in text for word in ["buy", "try", "start", "subscribe", "want", "interested"]):
            return "high_intent"

        # Greeting
        if any(word in text for word in ["hi", "hello", "hey"]):
            return "greeting"

        # Pricing (after high intent)
        if any(word in text for word in ["price", "pricing", "cost", "plan"]):
            return "pricing"

        # Gemini fallback (optional but useful)
        prompt = f"""
Classify the intent into ONE word:
greeting, pricing, high_intent

Message: {user_input}
"""
        try:
            response = self.model.generate_content(prompt)
            intent = response.text.strip().lower()

            if "greeting" in intent:
                return "greeting"
            elif "pricing" in intent:
                return "pricing"
            elif "high_intent" in intent:
                return "high_intent"
        except:
            pass

        return "general"

    def get_pricing(self):
        basic = self.data["pricing"]["basic"]
        pro = self.data["pricing"]["pro"]

        return f"""
Sure! Here are our plans:

Basic Plan – {basic['price']}
• {basic['features'][0]}
• {basic['features'][1]}

Pro Plan – {pro['price']}
• {pro['features'][0]}
• {pro['features'][1]}
• {pro['features'][2]}

Let me know if you'd like to get started 🙂
"""

    def handle_input(self, user_input):

        if user_input.strip() == "":
            return "Please type something 🙂"

        # 🔥 Lead collection flow
        if self.step == "name":
            self.memory["name"] = user_input
            self.step = "email"
            return f"Nice to meet you, {user_input} 😊\nCan you share your email?"

        elif self.step == "email":
            self.memory["email"] = user_input
            self.step = "platform"
            return "Got it 👍\nWhich platform do you create content on? (YouTube, Instagram, etc.)"

        elif self.step == "platform":
            self.memory["platform"] = user_input

            mock_lead_capture(
                self.memory["name"],
                self.memory["email"],
                self.memory["platform"]
            )

            self.step = None
            return "Awesome! You're all set 🎉\nOur team will reach out to you shortly."

        # 🔍 Intent detection
        intent = self.detect_intent(user_input)

        if intent == "greeting":
            return "Hey! 👋\nHow can I help you today?"

        elif intent == "pricing":
            return self.get_pricing()

        elif intent == "high_intent":
            self.step = "name"
            return "That’s great to hear! 🚀\nCan I get your name?"

        return "Hmm, I didn’t quite get that.\nYou can ask about pricing or say if you'd like to try a plan 🙂"