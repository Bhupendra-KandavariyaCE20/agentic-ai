def print_debug(tool_name, args):
    print("\n========================================")
    print(f"[Agent calling tool: {tool_name}]")
    print(f"[Arguments]: {args}")
    print("========================================\n")


def print_tool_result(result):
    print(f"[Tool result]: {result}")
    print("----------------------------------------\n")
