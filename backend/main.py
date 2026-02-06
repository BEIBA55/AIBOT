from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
from datetime import datetime

from bot.commands import CommandHandler
from bot.memory import ConversationMemory

app = FastAPI(title="AI Chat Bot API")

# CORS middleware для работы с фронтендом
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Инициализация компонентов бота
command_handler = CommandHandler()
memory = ConversationMemory()

class Message(BaseModel):
    text: str
    user_id: Optional[str] = "default"
    timestamp: Optional[str] = None

class BotResponse(BaseModel):
    message: str
    type: str = "text"  # text, image, data, error
    data: Optional[dict] = None
    timestamp: str

@app.get("/")
def read_root():
    return {"message": "AI Chat Bot API", "status": "running"}

@app.post("/chat", response_model=BotResponse)
async def chat(message: Message):
    """Основной endpoint для общения с ботом"""
    try:
        if not message.timestamp:
            message.timestamp = datetime.now().isoformat()
        
        # Сохраняем сообщение пользователя в память
        memory.add_message(message.user_id, "user", message.text, message.timestamp)
        
        # Обрабатываем команду
        response = command_handler.process(message.text, message.user_id)
        
        # Сохраняем ответ бота в память
        memory.add_message(message.user_id, "bot", response["message"], datetime.now().isoformat())
        
        return BotResponse(
            message=response["message"],
            type=response.get("type", "text"),
            data=response.get("data"),
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        return BotResponse(
            message=f"Произошла ошибка: {str(e)}",
            type="error",
            timestamp=datetime.now().isoformat()
        )

@app.get("/history/{user_id}")
def get_history(user_id: str):
    """Получить историю разговора пользователя"""
    return {"history": memory.get_history(user_id)}

@app.delete("/history/{user_id}")
def clear_history(user_id: str):
    """Очистить историю разговора пользователя"""
    memory.clear_history(user_id)
    return {"message": "История очищена"}

@app.get("/commands")
def get_commands():
    """Получить список доступных команд"""
    return {"commands": command_handler.get_available_commands()}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

