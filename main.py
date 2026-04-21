from agent import AutoStreamAgent

agent = AutoStreamAgent()

print("AutoStream AI Agent Started 🚀")

while True:
    user_input = input("You: ")
    response = agent.handle_input(user_input)
    print("Bot:", response)