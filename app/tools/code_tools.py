from app.tools.file_tools import read_raw_file
from app.llm.client import call_llm


def explain_code(path):
    code = read_raw_file(path)

    messages = [
        {
            "role": "system",
            "content": """
    You are a senior software engineer.

    Your task:
    - explain code clearly
    - summarize architecture
    - explain functions and flow
    - keep explanation beginner friendly
    """,
        },
        {
            "role": "user",
            "content": f"""
    Explain this code:

    {code}
    """,
        },
    ]

    response = call_llm(messages)

    return response.choices[0].message.content
