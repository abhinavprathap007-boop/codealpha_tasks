def get_bot_response(user_input: str) -> str:
    """
    Takes user input string, cleans it, and returns a predefined chatbot response
    using if-elif-else logic.
    """
    # Clean the input: convert to lowercase and remove leading/trailing whitespace
    cleaned_input = user_input.lower().strip()

    # Simple rule-based matching using if-elif-else
    if cleaned_input in ["hello", "hi", "hey", "greetings"]:
        return "Hi!"
    elif cleaned_input in ["how are you", "how are you doing", "how's it going"]:
        return "I'm fine, thanks!"
    elif cleaned_input in ["what is your name", "who are you"]:
        return "I am a simple rule-based ChatBot!"
    elif cleaned_input in ["help", "what can I say"]:
        return "You can greet me (e.g., 'hello'), ask how I am ('how are you'), or say 'bye' to quit."
    elif cleaned_input in ["bye", "goodbye", "see you", "exit", "quit"]:
        return "Goodbye!"
    else:
        return "I'm sorry, I didn't understand that. Type 'help' to see what you can ask!"


def start_chatbot():
    """
    Runs the main conversation loop, handling input/output and loop control.
    """
    print("=" * 45)
    print("   Welcome to Rule-Based Chatbot!  ")
    print("   (Type 'bye' or 'exit' to end the chat)")
    print("=" * 45)

    # Main conversation loop
    while True:
        try:
            user_input = input("\nYou: ")
        except (EOFError, KeyboardInterrupt):
            print("\nChatbot: Goodbye!")
            break

        # Check for empty input
        if not user_input.strip():
            print("Chatbot: Please type something!")
            continue

        # Get response from function
        response = get_bot_response(user_input)
        print(f"Chatbot: {response}")

        # Break the loop if the user says goodbye
        if user_input.lower().strip() in ["bye", "goodbye", "see you", "exit", "quit"]:
            break


if __name__ == "__main__":
    start_chatbot()
