import os
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage
from dotenv import load_dotenv

load_dotenv()

def generate_response(task_type, user_input):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY is missing in .env file.")

    chat = ChatOpenAI(
        model_name="gpt-3.5-turbo",
        temperature=0.4,
        max_tokens=300,
        openai_api_key=api_key
    )

    prompt_map = {
        "write": f"Write a short piece on: {user_input}",
        "rephrase": f"Rephrase the following text in a more professional tone:\n\n{user_input}",
        "summarize": f"Summarize this in 3 sentences:\n\n{user_input}",
        "tweet": f"Turn this into a 1-tweet-length post:\n\n{user_input}"
    }

    if task_type not in prompt_map:
        raise ValueError("Invalid task type. Choose from write, rephrase, summarize, or tweet.")

    message = HumanMessage(content=prompt_map[task_type])
    response = chat([message])
    print(f"\n🧠 {task_type.title()} Output:\n")
    print(response.content)

if __name__ == "__main__":
    print("📋 AI Productivity Assistant (GPT-3.5 Turbo)")
    print("Tasks: [write] [rephrase] [summarize] [tweet]")
    task = input("Choose task type: ").strip().lower()
    text = input("Paste your input text:\n> ")
    generate_response(task, text)
