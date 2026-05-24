import json
from app.llm.client import call_llm
from app.tools.registry import tools
from app.tools.weather import get_weather
from app.tools.math_tools import add
from app.tools.rag_tool import search_knowledge
from app.utils.debug import print_debug, print_tool_result
from app.agent.constants import SYSTEM_PROMPT
from app.tools.file_tools import list_files, read_raw_file
from app.tools.code_tools import explain_code

TOOL_FUNCTIONS = {
    "get_weather": get_weather,
    "add": add,
    "search_knowledge": search_knowledge,
    "explain_code": explain_code,
    "list_files": list_files,
    "read_raw_file": read_raw_file,
}


def run_agent():
    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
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
            # Store assistant tool-call message ONCE
            messages.append(msg)

            # tool_call = msg.tool_calls[0]
            for tool_call in msg.tool_calls:

                name = tool_call.function.name
                args = json.loads(tool_call.function.arguments)

                print_debug(name, args)

                try:
                    func = TOOL_FUNCTIONS.get(name)
                    if func:
                        result = func(**args)
                    else:
                        result = f"Tool {name} not found."
                except Exception as e:
                    result = f"Error calling tool {name}: {str(e)}"

                print_tool_result(result)

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": str(result),
                    }
                )
