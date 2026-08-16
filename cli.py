"""
Simple command-line interface for the FAQ Chatbot.
Run with: python cli.py
"""

from chatbot import FAQChatbot


def main():
    bot = FAQChatbot(faq_path="faqs.json")
    print("=" * 50)
    print(" FAQ Chatbot (CLI) - Type 'quit' to exit")
    print("=" * 50)

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ("quit", "exit", "bye"):
            print("Bot: Goodbye! 👋")
            break

        result = bot.get_response(user_input)
        print(f"Bot: {result['answer']}")


if __name__ == "__main__":
    main()
