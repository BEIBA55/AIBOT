from typing import List, Dict, Optional
from datetime import datetime

class ConversationMemory:
    """Класс для хранения истории разговоров"""
    
    def __init__(self, max_history: int = 100):
        self.memories: Dict[str, List[Dict]] = {}
        self.max_history = max_history
    
    def add_message(self, user_id: str, role: str, text: str, timestamp: str):
        """Добавляет сообщение в историю"""
        if user_id not in self.memories:
            self.memories[user_id] = []
        
        message = {
            "role": role,  # "user" или "bot"
            "text": text,
            "timestamp": timestamp
        }
        
        self.memories[user_id].append(message)
        
        # Ограничиваем размер истории
        if len(self.memories[user_id]) > self.max_history:
            self.memories[user_id] = self.memories[user_id][-self.max_history:]
    
    def get_history(self, user_id: str, limit: Optional[int] = None) -> List[Dict]:
        """Получает историю разговора пользователя"""
        if user_id not in self.memories:
            return []
        
        history = self.memories[user_id]
        if limit:
            return history[-limit:]
        return history
    
    def clear_history(self, user_id: str):
        """Очищает историю разговора пользователя"""
        if user_id in self.memories:
            self.memories[user_id] = []
    
    def get_context(self, user_id: str, last_n: int = 5) -> str:
        """Получает контекст последних сообщений для использования с ИИ"""
        history = self.get_history(user_id, limit=last_n)
        context = []
        for msg in history:
            role_label = "Пользователь" if msg["role"] == "user" else "Бот"
            context.append(f"{role_label}: {msg['text']}")
        return "\n".join(context)

