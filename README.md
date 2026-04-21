# AutoStream AI Agent

This project is a simple conversational assistant built for a fictional SaaS product called AutoStream, which provides automated video editing tools for content creators.

The main goal of this system is to handle user conversations and convert interested users into potential leads in a natural and structured way.

---

## 🔧 Features

- Understands user intent (greeting, pricing, or interest)
- Answers questions using a local knowledge base (JSON file)
- Maintains conversation flow across multiple steps
- Collects user details when they show interest
- Triggers a lead capture function after collecting all required data

---

## 💡 How It Works

The system works in a simple step-by-step flow:

1. User starts conversation (e.g., "Hi")
2. Agent identifies what the user wants
3. If the user asks about pricing → it fetches data from a JSON file
4. If the user shows interest → it starts collecting details:
   - Name
   - Email
   - Platform (YouTube, Instagram, etc.)
5. After collecting all details → it triggers a lead capture function

The idea was to keep the flow natural and not robotic.

---

## 🧠 Architecture Explanation

Instead of directly using a heavy framework, I first built the core logic manually to clearly understand how a conversational system works.

The system is divided into simple components:

- Intent detection (to understand user input)
- Knowledge retrieval from a JSON file
- Step-based conversation handling using memory
- Tool execution for lead capture

For intent detection, I used a hybrid approach:

- Simple keyword-based logic for reliability
- Gemini API for dynamic understanding

State is managed using a dictionary (`memory`) and a step variable to track where the user is in the conversation.

This makes the system easy to understand and extend later with frameworks like LangChain or LangGraph.

---

## ⚙️ How to Run

1. Install dependencies:
   pip install google-generativeai

2. Set API key (Gemini):

setx GEMINI_API_KEY "your_api_key_here"

3. Restart terminal

4. Run the project:

python main.py

---

## 📲 WhatsApp Integration (Concept)

This system can be integrated with WhatsApp using a webhook-based approach.

Flow:

1. User sends message on WhatsApp
2. Webhook receives the message
3. Backend processes it using the agent
4. Response is sent back to the user

This way, the same logic can be reused for real-world deployment.

---

## 🎯 Conclusion

This project focuses on building a simple and practical conversational system that:

- Understands user needs
- Responds with correct information
- Converts conversations into actionable leads

The main goal was to make the interaction feel natural rather than scripted.
