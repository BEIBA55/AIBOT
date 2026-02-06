# 🚀 Инструкция по установке

## Требования

- **Python 3.8+** - [Скачать Python](https://www.python.org/downloads/)
- **Node.js 14+** - [Скачать Node.js](https://nodejs.org/)
- **npm** (устанавливается вместе с Node.js)

## ⚠️ Важно для Windows

При установке Python обязательно отметьте галочку **"Add Python to PATH"**!

## 📦 Установка

### Шаг 1: Установка Backend зависимостей

**Вариант 1: Автоматическая установка (Windows)**
```bash
install_backend.bat
```

**Вариант 2: Ручная установка**

В PowerShell или командной строке:
```bash
cd backend
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

**Если команда `python` не работает:**
- Попробуйте `python3` или `py`
- Убедитесь, что Python установлен и добавлен в PATH
- Перезапустите терминал после установки Python

### Шаг 2: Установка Frontend зависимостей

```bash
cd frontend
npm install
```

## ▶️ Запуск

### Backend

**Windows:**
```bash
start_backend.bat
```

**Или вручную:**
```bash
cd backend
python main.py
```

Backend запустится на `http://localhost:8000`

### Frontend

**Windows:**
```bash
start_frontend.bat
```

**Или вручную:**
```bash
cd frontend
npm start
```

Frontend откроется автоматически в браузере на `http://localhost:3000`

## 🔧 Решение проблем

### Проблема: "pip не распознан"

**Решение:** Используйте `python -m pip` вместо `pip`

```bash
python -m pip install -r requirements.txt
```

### Проблема: "python не распознан"

**Решение:**
1. Убедитесь, что Python установлен
2. Проверьте PATH: `echo %PATH%`
3. Попробуйте `python3` или `py`
4. Переустановите Python с галочкой "Add Python to PATH"

### Проблема: "npm не распознан"

**Решение:**
1. Установите Node.js с официального сайта
2. Перезапустите терминал
3. Проверьте установку: `node --version`

### Проблема: Backend не запускается

**Решение:**
1. Проверьте, что порт 8000 свободен
2. Убедитесь, что все зависимости установлены
3. Проверьте логи ошибок в консоли

### Проблема: Frontend не подключается к Backend

**Решение:**
1. Убедитесь, что Backend запущен на порту 8000
2. Проверьте URL в `frontend/src/components/ChatBot.js`
3. Проверьте CORS настройки в `backend/main.py`

## ✅ Проверка установки

После установки проверьте:

```bash
# Проверка Python
python --version

# Проверка pip
python -m pip --version

# Проверка Node.js
node --version

# Проверка npm
npm --version
```

Все команды должны выполниться без ошибок!

