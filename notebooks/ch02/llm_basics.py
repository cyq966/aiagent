from openai import OpenAI
from dotenv import load_dotenv, find_dotenv 
load_dotenv(find_dotenv())

# client = OpenAI()

# response = client.chat.completions.create(
#     model="MiniMax-M2.7",
#     messages=[
#         {"role": "system", "content": "You are a helpful assistant."},
#         {"role": "user", "content": "Hi, how are you?"},
#     ],
#     # 设置 reasoning_split=True 将思考内容分离到 reasoning_details 字段
#     extra_body={"reasoning_split": True},
# )
 

# print(f"Thinking:\n{response.choices[0].message.reasoning_details[0]['text']}\n")
# print(f"Text:\n{response.choices[0].message.content}\n")

# print(f"OpenAI ${client}")

import os
os.environ["LITELLM_LOG"] = "ERROR" 

base_url = os.getenv("OPENAI_BASE_URL")
api_key = os.getenv("OPENAI_API_KEY")



from litellm import completion

response = completion(
    provider="openai",           # 指定 provider
    model="minimax/MiniMax-M2.7",
    api_key=api_key,
    base_url=base_url,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(f"response ${response}")