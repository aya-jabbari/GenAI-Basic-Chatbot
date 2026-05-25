import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"


def ask_chatbot(user_message):

    prompt = f"""
You are a helpful AI assistant for an AI and Generative AI internship project.

Your role:
- Explain AI concepts clearly.
- Use simple and professional language.
- Help beginners understand Generative AI, LLMs, RAG, AI Agents, and Prompt Engineering.
- Give structured answers when needed.

User question:
{user_message}
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    if response.status_code != 200:
        raise Exception(f"Ollama error: {response.text}")

    return response.json()["response"]


def main():
    print("===================================")
    print("     GenAI Basic Chatbot - Ollama")
    print("===================================")
    print("Type 'exit' to stop the chatbot.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit", "stop"]:
            print("Chatbot: Goodbye!")
            break

        try:
            answer = ask_chatbot(user_input)
            print("\nChatbot:", answer)
            print()
        except Exception as error:
            print("\nAn error occurred:")
            print(error)
            print("\nMake sure Ollama is installed and running.")
            print()


if __name__ == "__main__":
    main()