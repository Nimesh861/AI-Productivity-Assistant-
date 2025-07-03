# test_llm.py
import os
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage

def main():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set.")

    chat = ChatOpenAI(
        model_name="gpt-3.5-turbo",
        temperature=0.0,
        max_tokens=200,  # limit output length
        openai_api_key=api_key
    )

    # Shorter, clear prompt to reduce token usage
    user_message = HumanMessage(content="Briefly explain Ai Agent in under 100 words.")

    response = chat([user_message])
    print("LLM says:", response.content.strip())

if __name__ == "__main__":
    main()
