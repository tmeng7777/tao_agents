"""
Sample Agent using Google ADK
This agent greets users and tells them the current time.
"""

from datetime import datetime
from google import genai
from google.adk.agents.llm_agent import Agent


def get_current_time() -> str:
    """
    Get the current time in a human-readable format.

    Returns:
        str: The current date and time
    """
    now = datetime.now()
    return now.strftime("%A, %B %d, %Y at %I:%M:%S %p")


# Create the greeting agent using Google ADK
root_agent = Agent(
    model="gemini-3-flash-preview",
    name="time_reporting_agent",
    instruction=(
        "You are a friendly greeting agent. "
        "When users talk to you, greet them warmly. "
        "When they ask about the time, use the get_current_time tool to tell them the current time."
    ),
    tools=[get_current_time],
)


def main():
    """
    Main function to demonstrate the agent.
    """
    import os

    # Get API key from environment variable
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        print("Error: Please set GOOGLE_API_KEY environment variable")
        print("You can get an API key from: https://makersuite.google.com/app/apikey")
        return

    # Configure the agent with API key
    os.environ["GOOGLE_API_KEY"] = api_key

    # Example conversations
    print("\n" + "="*60)
    print("Example 1: Greeting")
    print("="*60)
    user_msg = "Hello!"
    print(f"User: {user_msg}")
    response = root_agent.execute(user_msg)
    print(f"Agent: {response}")

    print("\n" + "="*60)
    print("Example 2: Asking for time")
    print("="*60)
    user_msg = "What time is it?"
    print(f"User: {user_msg}")
    response = root_agent.execute(user_msg)
    print(f"Agent: {response}")

    print("\n" + "="*60)
    print("Example 3: Combined greeting and time")
    print("="*60)
    user_msg = "Hi there! Can you tell me what time it is?"
    print(f"User: {user_msg}")
    response = root_agent.execute(user_msg)
    print(f"Agent: {response}")

    # Interactive mode
    print("\n" + "="*60)
    print("Interactive Mode (type 'quit' to exit)")
    print("="*60)
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("Goodbye!")
            break

        if user_input:
            response = root_agent.execute(user_input)
            print(f"Agent: {response}")


if __name__ == "__main__":
    main()
