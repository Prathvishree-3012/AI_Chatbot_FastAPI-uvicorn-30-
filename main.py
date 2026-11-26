from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google import genai
from google.genai import types
from dotenv import load_dotenv
from conversation import ConversationManager
from pathlib import Path
import os
import uuid

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found")

# Initialize Gemini
client = genai.Client(api_key=api_key)

# Initialize FastAPI
app = FastAPI(title="AI Chatbot")

# Initialize conversation manager
chat_manager = ConversationManager(max_context_tokens=8000)


class ChatRequest(BaseModel):
    message: str
    conversation_id: str | None = None


@app.get("/")
def home():
    return {"message": "My AI Chatbot is running!"}


@app.post("/chat")
def chat(request: ChatRequest):

    conversation_id = request.conversation_id or str(uuid.uuid4())

    try:
        chat_manager.add_message(
            conversation_id, "user", request.message
        )

        history = chat_manager.get_history(conversation_id)

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=history,
            config=types.GenerateContentConfig(
                system_instruction="You are a helpful AI assistant."
            )
        )

        answer = response.text

        if not answer:
            raise ValueError("Gemini returned an empty response")

        chat_manager.add_message(
            conversation_id, "model", answer
        )

        return {
            "conversation_id": conversation_id,
            "user_message": request.message,
            "ai_response": answer
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/chat/{conversation_id}")
def clear_chat(conversation_id: str):

    chat_manager.clear_conversation(conversation_id)

    return {"message": "Conversation cleared!"}

