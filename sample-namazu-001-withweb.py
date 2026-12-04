import os

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.responses import ResponseInputParam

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
response = client.responses.create(
  model="sakana/sakana-namazu",
  input=[
          {
            "role": "user",
            "content": first_question
          }
        ],
  reasoning={"effort": "medium"},
  include=["reasoning.encrypted_content"],
  store=False,
)

print("=== 1回目の回答 ===")
print(response.output_text)

# OpenRouter is stateless; replay all output items, including reasoning.
messages: ResponseInputParam = [
  {"role": "user", "content": first_question},
  *(item.model_dump(exclude_none=True) for item in response.output),
  {"role": "user", "content": second_question}
]

# Second API call - model continues reasoning from where it left off
print("=== 2回目の質問 ===")
print(second_question)
response2 = client.responses.create(
  model="sakana/sakana-namazu",
  tools=[{"type": "web_search"}],
  input=messages,
  reasoning={"effort": "medium"},
  include=["reasoning.encrypted_content"],
  store=False,
)
print("=== 2回目の回答 ===")
print(response2.output_text)