from app.config import get_client

client = get_client()


def call_llm(messages, tools=None):
    return client.chat.completions.create(
        model="openai/gpt-oss-120b:free",
        messages=messages,
        tools=tools,
    )
