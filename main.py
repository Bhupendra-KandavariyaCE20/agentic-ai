import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def get_weather(location):
    return f"The current weather in {location} is sunny with a temperature of 25°C."


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Fetches the current weather for a specified location.",
            "parameters": {
                "type": "object",
                "properties": {"location": {"type": "string"}},
                "required": ["location"],
            },
        },
    }
]

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

messages = [
    {
        "role": "system",
        "content": "You are an AI teacher helping a student learn Agentic AI.",
    }
]

print("Chatbot started! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b:free",
        messages=messages,
        tools=tools,
    )

    msg = response.choices[0].message

    if msg.tool_calls:
        tool_call = msg.tool_calls[0]
        function_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)

        if function_name == "get_weather":
            result = get_weather(arguments["location"])

            messages.append(msg)  # important
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result,
                }
            )

            final_response = client.chat.completions.create(
                model="openai/gpt-oss-120b:free",
                messages=messages,
            )

            final_msg = final_response.choices[0].message
            print("AI:", final_msg.content)

            messages.append(final_msg)

    else:
        print("AI:", msg.content)
        messages.append(msg)

    print()
