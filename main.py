from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from langchain_openai.chat_models import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import httpx

load_dotenv()

app = FastAPI()

# ✅ Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to your frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ✅ Request model
class ChatRequest(BaseModel):
    message: str


@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    user_input = request.message

    if "test" in user_input.lower():
        return {"reply": "This is a mock response (GenAI unavailable)."}

    try:
        response = await llm.ainvoke([
            HumanMessage(content=user_input)
        ])
        return {"reply": response.content}
    except Exception as e:
        return {"reply": f"Error: {str(e)}"}
