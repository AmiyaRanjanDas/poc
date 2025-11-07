# import os
# from dotenv import load_dotenv
# from openai import OpenAI

# # Load .env file
# load_dotenv()

# # Get key
# api_key = os.getenv("OPENAI_API_KEY")

# # Initialize client correctly
# client = OpenAI(api_key=api_key)

# try:
#     response = client.chat.completions.create(
#         model="gpt-4o-mini",
#         messages=[{"role": "user", "content": "Hello, can you hear me?"}]
#     )
#     print(response.choices[0].message.content)
# except Exception as e:
#     print("Error:", e)

from langchain_openai.chat_models import ChatOpenAI

import os
import httpx

client = httpx.Client(verify=False)

llm = ChatOpenAI(
    base_url="https://genailab.tcs.in",
    model="azure_ai/genailab-maas-DeepSeek-V3-0324",
    api_key="sk-INQ2XmqjeTK6C9fPzrqh4Q",
    http_client=client
)

result=llm.invoke("Hello")
print(result)
exit
