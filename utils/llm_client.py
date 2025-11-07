import httpx
from langchain_openai import ChatOpenAI

def get_llm():
    client = httpx.Client(verify=False)
    llm = ChatOpenAI(
        base_url="https://genailab.tcs.in",
        model="azure_ai/genailab-maas-DeepSeek-V3-0324",
        api_key="sk-INQ2XmqjeTK6C9fPzrqh4Q",
        http_client=client,
        temperature=0.2
    )
    return llm
