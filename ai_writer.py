import os
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def run_writer(prompt: str):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("❌ OPENAI_API_KEY is missing. Please add it to your .env file.")

    # Set up the chat model with cost-saving constraints
    chat = ChatOpenAI(
        model_name="gpt-3.5-turbo",
        temperature=0.3,
        max_tokens=300,  # ~225 words
        openai_api_key=api_key
    )

    message = HumanMessage(content=prompt)
    response = chat([message])
    print("\n📝 AI Suggestion:\n")
    print(response.content)

if __name__ == "__main__":
    print("🧠 Welcome to the AI Writing Assistant!")
    user_input = input("👉 Enter your sentence or ask for rewriting help:\n> ")
    run_writer(user_input)
