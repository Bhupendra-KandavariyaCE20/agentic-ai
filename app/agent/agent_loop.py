import json
from app.llm.client import call_llm
from app.tools.registry import tools
from app.tools.weather import get_weather
from app.tools.math_tools import add
from app.tools.rag_tool import search_knowledge


def run_agent():
    messages = [
        {
            "role": "system",
            "content": """
        You are an AI agent.
        Rules:
        - ALWAYS use tools when calculations are needed
        - ALWAYS use tools when you need to search for information
        - DO NOT do math in your head
        - If multiple steps are needed, call tools step by step
        - Use one tool at a time
        - Only give final answer after all tool calls are done
        """,
        }
    ]

    print("Agent started (type exit)\n")

    while True:
        user_input = input("You: ")

        if user_input == "exit":
            break

        messages.append({"role": "user", "content": user_input})

        while True:
            response = call_llm(messages, tools)
            msg = response.choices[0].message

            # If there are no tool calls, we can break the loop and wait for the next user input
            if not msg.tool_calls:
                print("AI:", msg.content)
                messages.append(msg)
                break

            tool_call = msg.tool_calls[0]
            name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)

            print(f"\n[Agent calling tool: {name} with {args}]")

            if name == "get_weather":
                result = get_weather(args["location"])
            elif name == "add":
                result = add(args["a"], args["b"])
            elif name == "search_knowledge":
                result = search_knowledge(args["query"])
            else:
                result = f"Unknown tool: {name}"

            messages.append(msg)
            messages.append(
                {"role": "tool", "tool_call_id": tool_call.id, "content": str(result)}
            )
