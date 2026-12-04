import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=os.environ["OPENROUTER_API_KEY"],
)

first_question = "Java で、JUnitをSpring Bootプロジェクトに導入する場合の手順が知りたいです。"
second_question = "JUnit は、JUnit 6 のバージョンが公開されているのではないですか？"

# First API call with reasoning
print("=== 1回目の質問 ===")
print(first_question)
response = client.chat.completions.create(
  model="sakana/sakana-namazu",
  messages=[
          {
            "role": "user",
            "content": first_question
          }
        ],
  extra_body={"reasoning": {"enabled": True}}
)

# Extract the assistant message with reasoning_details
response = response.choices[0].message
print("=== 1回目の回答 ===")
print(response.content)

# Preserve the assistant message with reasoning_details
messages = [
  {"role": "user", "content": first_question},
  {
    "role": "assistant",
    "content": response.content,
    "reasoning_details": response.reasoning_details  # Pass back unmodified
  },
  {"role": "user", "content": second_question}
]

# Second API call - model continues reasoning from where it left off
print("=== 2回目の質問 ===")
print(second_question)
response2 = client.chat.completions.create(
  model="sakana/sakana-namazu",
  messages=messages,
  extra_body={"reasoning": {"enabled": True}}
)
print("=== 2回目の回答 ===")
print(response2.choices[0].message.content)