import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
question = input("Please Enter your question : ")
response = client.chat.completions.create(
    # model="nvidia/nemotron-3-super-120b-a12b:free",
    model="openai/gpt-oss-120b:free",
    messages=[
        {"role": "user", "content": question}
    ]
)

print(response.choices[0].message.content)
