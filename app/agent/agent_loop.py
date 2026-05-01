import json
from app.llm.client import call_llm
from app.tools.registry import tools
from app.tools.weather import get_weather
from app.tools.math_tools import add


def run_agent():
    messages = [{"role": "system", "content": "You are an AI assistant."}]

    print("Agent started (type exit)\n")

    while True:
        user_input = input("You: ")

        if user_input == "exit":
            break

        messages.append({"role": "user", "content": user_input})

        response = call_llm(messages, tools)
        msg = response.choices[0].message

        if msg.tool_calls:
            tool_call = msg.tool_calls[0]
            name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)

            if name == "get_weather":
                result = get_weather(args["location"])
            elif name == "add":
                result = add(args["a"], args["b"])

            messages.append(msg)
            messages.append(
                {"role": "tool", "tool_call_id": tool_call.id, "content": str(result)}
            )

            final = call_llm(messages)
            final_msg = final.choices[0].message

            print("AI:", final_msg.content)
            messages.append(final_msg)

        else:
            print("AI:", msg.content)
            messages.append(msg)
