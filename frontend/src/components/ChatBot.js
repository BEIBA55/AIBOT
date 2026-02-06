import React, { useState, useEffect, useRef } from 'react';
import './ChatBot.css';
import axios from 'axios';

const API_URL = 'http://localhost:8000';

const ChatBot = () => {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);
  const userId = 'user_' + Date.now();

  useEffect(() => {
    // Приветственное сообщение
    setMessages([{
      text: 'Привет! Я умный чат-бот. Напиши /help чтобы увидеть все мои возможности!',
      sender: 'bot',
      timestamp: new Date().toISOString()
    }]);
  }, []);

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const sendMessage = async (e) => {
    e.preventDefault();
    if (!input.trim() || loading) return;

    const userMessage = {
      text: input,
      sender: 'user',
      timestamp: new Date().toISOString()
    };

    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setLoading(true);

    try {
      const response = await axios.post(`${API_URL}/chat`, {
        text: input,
        user_id: userId,
        timestamp: new Date().toISOString()
      });

      const botMessage = {
        text: response.data.message,
        sender: 'bot',
        timestamp: response.data.timestamp,
        type: response.data.type,
        data: response.data.data
      };

      setMessages(prev => [...prev, botMessage]);
      
      // Если это команда YouTube, открываем ссылку
      if (response.data.type === 'youtube' && response.data.data?.url) {
        window.open(response.data.data.url, '_blank');
      }
    } catch (error) {
      const errorMessage = {
        text: 'Извините, произошла ошибка при отправке сообщения. Убедитесь, что backend запущен.',
        sender: 'bot',
        timestamp: new Date().toISOString(),
        type: 'error'
      };
      setMessages(prev => [...prev, errorMessage]);
      console.error('Error:', error);
    } finally {
      setLoading(false);
    }
  };

  const formatTime = (timestamp) => {
    const date = new Date(timestamp);
    return date.toLocaleTimeString('ru-RU', { hour: '2-digit', minute: '2-digit' });
  };

  return (
    <div className="chatbot-container">
      <div className="chatbot-header">
        <div className="chatbot-title">
          <h1>AI Chat Bot</h1>
        </div>
        <div className="chatbot-subtitle">Умный помощник с множеством функций</div>
      </div>

      <div className="chatbot-messages">
        {messages.map((msg, index) => (
          <div key={index} className={`message ${msg.sender}`}>
            <div className="message-content">
              <div className="message-text">{msg.text}</div>
              {msg.data && (
                <div className="message-data">
                  {msg.data.temperature && (
                    <div className="data-item">Температура: {msg.data.temperature}°C</div>
                  )}
                  {msg.data.result !== undefined && (
                    <div className="data-item">Результат: {msg.data.result}</div>
                  )}
                </div>
              )}
              <div className="message-time">{formatTime(msg.timestamp)}</div>
            </div>
          </div>
        ))}
        {loading && (
          <div className="message bot">
            <div className="message-content">
              <div className="message-text typing-indicator">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      <form className="chatbot-input-form" onSubmit={sendMessage}>
        <input
          type="text"
          className="chatbot-input"
          placeholder="Введите сообщение или команду..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          disabled={loading}
        />
        <button
          type="submit"
          className="chatbot-send-button"
          disabled={loading || !input.trim()}
        >
          {loading ? '...' : '→'}
        </button>
      </form>
    </div>
  );
};

export default ChatBot;

