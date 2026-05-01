import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
messages = [
    {
        "role": "system",
        "content": """
            You are an AI teacher helping a student learn Agentic AI.
            Rules:
            - Explain simply
            - Use real-world analogies
            - Keep answers short
            - If needed, ask a follow-up question
        """,
    }
]
print("Chatbot started! Type 'exit' to quit.\n")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    messages.append({"role": "user", "content": user_input})

    stream = client.chat.completions.create(
        # model="nvidia/nemotron-3-super-120b-a12b:free",
        model="openai/gpt-oss-120b:free",
        messages=messages,
        stream=True,
    )
    ai_reply = ""
    for chunk in stream:
        if chunk.choices[0].delta.content:
            token = chunk.choices[0].delta.content
            print(token, end="", flush=True)
            ai_reply += token

    print("\n")

    messages.append({"role": "assistant", "content": ai_reply})
