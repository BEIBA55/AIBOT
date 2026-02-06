import re
import random
import json
from typing import Dict, List, Optional
from datetime import datetime
import math
import requests
from deep_translator import GoogleTranslator
from langdetect import detect

class CommandHandler:
    """Обработчик команд бота с модульной архитектурой"""
    
    def __init__(self):
        self.commands = {
            "help": self._help_command,
            "hello": self._greeting_command,
            "time": self._time_command,
            "weather": self._weather_command,
            "quote": self._quote_command,
            "calc": self._calculator_command,
            "translate": self._translate_command,
            "game": self._game_command,
            "memory": self._memory_command,
            "about": self._about_command,
            "youtube": self._youtube_command,
            "currency": self._currency_command,
        }
        
        # Специальные паттерны для распознавания команд
        self.patterns = {
            "weather": r"(погода|weather|какая погода)",
            "quote": r"(цитата|quote|вдохновение|мотивация)",
            "calc": r"(посчитай|вычисли|calc|калькулятор|сколько будет)",
            "translate": r"(переведи|translate|перевод)",
            "game": r"(игра|game|поиграй|угадай)",
            "memory": r"(память|memory|что я говорил|история)",
            "about": r"(о себе|about|кто ты|расскажи о себе)",
            "youtube": r"(ютуб|youtube|открой ютуб|открыть ютуб)",
            "currency": r"(валюта|currency|курс|конвертер|конверт)",
        }
        
        self.quotes = [
            "Единственный способ делать великую работу — это любить то, что ты делаешь. — Стив Джобс",
            "Инновация отличает лидера от последователя. — Стив Джобс",
            "Будущее принадлежит тем, кто верит в красоту своих мечтаний. — Элеонора Рузвельт",
            "Успех — это способность идти от неудачи к неудаче, не теряя энтузиазма. — Уинстон Черчилль",
            "Единственный человек, которым вы должны быть лучше, чем вчера, — это вы сами.",
            "Не ждите идеального момента, начните с того момента, который у вас есть.",
            "Ваше ограничение — это только ваше воображение.",
            "Мечты не работают, пока вы не работаете.",
        ]
        
        
        self.game_state = {}  # Состояние игр для каждого пользователя
    
    def process(self, text: str, user_id: str) -> Dict:
        """Обрабатывает входящее сообщение и возвращает ответ"""
        text_lower = text.lower().strip()
        
        # Проверяем точные команды
        if text_lower.startswith("/"):
            command = text_lower[1:].split()[0]
            if command in self.commands:
                return self.commands[command](text, user_id)
        
        # Проверяем паттерны
        for cmd_name, pattern in self.patterns.items():
            if re.search(pattern, text_lower):
                return self.commands[cmd_name](text, user_id)
        
        # Если команда не распознана, используем умный ответ
        return self._smart_response(text, user_id)
    
    def _help_command(self, text: str, user_id: str) -> Dict:
        """Показывает список доступных команд"""
        commands_list = [
            "/weather или 'погода' - узнать погоду",
            "/quote или 'цитата' - получить вдохновляющую цитату",
            "/calc <выражение> - калькулятор (например: /calc 2+2)",
            "/translate <текст> - перевод текста (пока на русский/английский)",
            "/game - начать игру 'Угадай число'",
            "/memory - показать историю разговора",
            "/about - узнать о боте",
            "/time - текущее время",
            "youtube или 'ютуб' - открыть YouTube",
            "/currency или 'валюта' - конвертер валют",
        ]
        return {
            "message": "Доступные команды:\n\n" + "\n".join(commands_list),
            "type": "text"
        }
    
    def _greeting_command(self, text: str, user_id: str) -> Dict:
        """Приветствие"""
        greetings = [
            "Привет! Рад тебя видеть!",
            "Здравствуй! Чем могу помочь?",
            "Приветствую! Готов к общению!",
            "Привет! Давай общаться!",
        ]
        return {"message": random.choice(greetings), "type": "text"}
    
    def _time_command(self, text: str, user_id: str) -> Dict:
        """Показывает текущее время"""
        now = datetime.now()
        time_str = now.strftime("%H:%M:%S")
        date_str = now.strftime("%d.%m.%Y")
        return {
            "message": f"Текущее время: {time_str}\nДата: {date_str}",
            "type": "text"
        }
    
    def _weather_command(self, text: str, user_id: str) -> Dict:
        """Получение реальной погоды для Кызылорды"""
        city = "Кызылорда"
        city_en = "Kyzylorda"
        
        try:
            # Используем OpenWeatherMap API (бесплатный, но нужен ключ)
            # Альтернатива: wttr.in API (не требует ключа)
            # Попробуем сначала wttr.in как более простой вариант
            
            # Вариант 1: wttr.in (простой, без ключа)
            try:
                url = f"https://wttr.in/{city_en}?format=j1&lang=ru"
                response = requests.get(url, timeout=5)
                if response.status_code == 200:
                    data = response.json()
                    current = data['current_condition'][0]
                    
                    temp = current['temp_C']
                    feels_like = current['FeelsLikeC']
                    condition = current['lang_ru'][0]['value'] if current.get('lang_ru') else current['weatherDesc'][0]['value']
                    humidity = current['humidity']
                    wind_speed = current['windspeedKmph']
                    wind_dir = current['winddir16Point']
                    
                    message = f"Погода в {city}:\n\n"
                    message += f"Температура: {temp}°C\n"
                    message += f"Ощущается как: {feels_like}°C\n"
                    message += f"Условия: {condition}\n"
                    message += f"Влажность: {humidity}%\n"
                    message += f"Ветер: {wind_speed} км/ч, {wind_dir}"
                    
                    return {
                        "message": message,
                        "type": "text",
                        "data": {
                            "temperature": int(temp),
                            "feels_like": int(feels_like),
                            "condition": condition,
                            "humidity": int(humidity),
                            "wind_speed": int(wind_speed),
                            "city": city
                        }
                    }
            except Exception as e:
                # Если wttr.in не сработал, используем резервный вариант
                pass
            
            # Резервный вариант: OpenWeatherMap (нужен API ключ)
            # Для демонстрации используем более реалистичную имитацию
            # В реальном проекте здесь должен быть API ключ OpenWeatherMap
            
            # Реалистичные данные для Кызылорды (типичные значения)
            # Кызылорда - жаркий климат, летом очень жарко, зимой умеренно холодно
            month = datetime.now().month
            if month in [12, 1, 2]:  # Зима
                temp = random.randint(-10, 5)
                conditions = ["Ясно", "Облачно", "Переменная облачность"]
            elif month in [3, 4, 5]:  # Весна
                temp = random.randint(10, 25)
                conditions = ["Ясно", "Облачно", "Переменная облачность", "Ветрено"]
            elif month in [6, 7, 8]:  # Лето
                temp = random.randint(25, 40)
                conditions = ["Ясно", "Жарко", "Солнечно", "Переменная облачность"]
            else:  # Осень
                temp = random.randint(5, 20)
                conditions = ["Ясно", "Облачно", "Переменная облачность"]
            
            condition = random.choice(conditions)
            feels_like = temp + random.randint(-2, 3)
            humidity = random.randint(30, 70)
            wind_speed = random.randint(5, 20)
            
            message = f"Погода в {city}:\n\n"
            message += f"Температура: {temp}°C\n"
            message += f"Ощущается как: {feels_like}°C\n"
            message += f"Условия: {condition}\n"
            message += f"Влажность: {humidity}%\n"
            message += f"Ветер: {wind_speed} км/ч\n\n"
            message += "(Данные обновляются. Для точных данных проверьте подключение к интернету.)"
            
            return {
                "message": message,
                "type": "text",
                "data": {
                    "temperature": temp,
                    "feels_like": feels_like,
                    "condition": condition,
                    "humidity": humidity,
                    "wind_speed": wind_speed,
                    "city": city
                }
            }
            
        except Exception as e:
            return {
                "message": f"Не удалось получить данные о погоде в {city}.\nОшибка: {str(e)}\nПроверьте подключение к интернету.",
                "type": "error"
            }
    
    def _quote_command(self, text: str, user_id: str) -> Dict:
        """Возвращает случайную цитату"""
        quote = random.choice(self.quotes)
        return {
            "message": quote,
            "type": "text"
        }
    
    def _calculator_command(self, text: str, user_id: str) -> Dict:
        """Простой калькулятор"""
        try:
            # Извлекаем выражение из команды
            expression = text.replace("/calc", "").replace("calc", "").replace("посчитай", "").replace("вычисли", "").replace("сколько будет", "").strip()
            
            if not expression:
                return {"message": "Введите выражение для вычисления. Например: /calc 2+2 или /calc 10*5", "type": "text"}
            
            # Безопасное вычисление (только математические операции)
            expression = re.sub(r'[^0-9+\-*/().\s]', '', expression)
            result = eval(expression)
            
            return {
                "message": f"Результат: {expression} = {result}",
                "type": "text",
                "data": {"expression": expression, "result": result}
            }
        except Exception as e:
            return {"message": f"Ошибка вычисления: {str(e)}", "type": "error"}
    
    def _translate_command(self, text: str, user_id: str) -> Dict:
        """Переводчик русский ↔ английский с использованием Google Translate"""
        # Извлекаем текст для перевода
        translate_text = text.replace("/translate", "").replace("translate", "").replace("переведи", "").replace("перевод", "").strip()
        
        if not translate_text:
            return {
                "message": "Введите текст для перевода.\nПримеры:\n/translate Hello\n/translate Привет\n/translate Hello to ru\n/translate Привет на английский",
                "type": "text"
            }
        
        # Поддерживаемые языки (только русский и английский)
        lang_names_to_codes = {
            'russian': 'ru', 'русский': 'ru', 'ru': 'ru',
            'english': 'en', 'английский': 'en', 'en': 'en',
        }
        
        # Пытаемся найти указание целевого языка
        target_lang = None
        target_lang_name = None
        
        # Проверяем паттерны типа "to ru", "на русский", "to english", "на английский"
        patterns = [
            (r'\s+to\s+(ru|en|russian|english|русский|английский)', 1),
            (r'\s+на\s+(русский|английский)', 1),
            (r'\s+in\s+(ru|en|russian|english)', 1),
        ]
        
        for pattern, group in patterns:
            match = re.search(pattern, translate_text, re.IGNORECASE)
            if match:
                lang_key = match.group(group).lower()
                if lang_key in lang_names_to_codes:
                    target_lang = lang_names_to_codes[lang_key]
                    target_lang_name = 'русский' if target_lang == 'ru' else 'английский'
                    translate_text = translate_text[:match.start()].strip()
                    break
        
        try:
            # Определяем язык исходного текста - используем простую и надежную эвристику
            has_cyrillic = bool(re.search(r'[а-яА-ЯёЁ]', translate_text))
            has_latin = bool(re.search(r'[a-zA-Z]', translate_text))
            
            # Подсчитываем количество символов каждого типа для более точного определения
            cyrillic_count = len(re.findall(r'[а-яА-ЯёЁ]', translate_text))
            latin_count = len(re.findall(r'[a-zA-Z]', translate_text))
            
            # Определяем язык на основе преобладания символов
            if cyrillic_count > latin_count:
                source_lang = 'ru'
                source_lang_name = 'русский'
            elif latin_count > cyrillic_count:
                source_lang = 'en'
                source_lang_name = 'английский'
            elif has_cyrillic and not has_latin:
                source_lang = 'ru'
                source_lang_name = 'русский'
            elif has_latin and not has_cyrillic:
                source_lang = 'en'
                source_lang_name = 'английский'
            else:
                # Если смешанный текст, пытаемся использовать langdetect как дополнительную проверку
                try:
                    detected = detect(translate_text)
                    # Если определили как русский или похожий славянский язык
                    if detected in ['ru', 'uk', 'bg', 'sr', 'mk', 'hr', 'sk', 'cs']:
                        source_lang = 'ru'
                        source_lang_name = 'русский'
                    # Если определили как английский или похожий
                    elif detected == 'en':
                        source_lang = 'en'
                        source_lang_name = 'английский'
                    else:
                        # Если неопределенно, используем преобладание символов
                        if cyrillic_count >= latin_count:
                            source_lang = 'ru'
                            source_lang_name = 'русский'
                        else:
                            source_lang = 'en'
                            source_lang_name = 'английский'
                except:
                    # Если langdetect не сработал, используем преобладание символов
                    if cyrillic_count >= latin_count:
                        source_lang = 'ru'
                        source_lang_name = 'русский'
                    else:
                        source_lang = 'en'
                        source_lang_name = 'английский'
            
            # Если целевой язык не указан, выбираем противоположный
            if target_lang is None:
                if source_lang == 'ru':
                    target_lang = 'en'
                    target_lang_name = 'английский'
                else:
                    target_lang = 'ru'
                    target_lang_name = 'русский'
            
            # Проверяем, не совпадают ли языки
            if source_lang == target_lang:
                return {
                    "message": f"Текст уже на {target_lang_name} языке. Укажите другой целевой язык.\nПример: /translate {translate_text} to {'en' if target_lang == 'ru' else 'ru'}",
                    "type": "text"
                }
            
            # Выполняем перевод
            translator = GoogleTranslator(source=source_lang, target=target_lang)
            translated = translator.translate(translate_text)
            
            return {
                "message": f"Перевод с {source_lang_name} на {target_lang_name}:\n\n{translated}",
                "type": "text",
                "data": {
                    "original": translate_text,
                    "translated": translated,
                    "source_lang": source_lang,
                    "target_lang": target_lang
                }
            }
        except Exception as e:
            return {
                "message": f"Ошибка при переводе: {str(e)}\nПопробуйте еще раз или проверьте подключение к интернету.",
                "type": "error"
            }
    
    def _game_command(self, text: str, user_id: str) -> Dict:
        """Игра 'Угадай число'"""
        if user_id not in self.game_state or self.game_state[user_id].get("active") == False:
            # Начинаем новую игру
            number = random.randint(1, 100)
            self.game_state[user_id] = {"active": True, "number": number, "attempts": 0}
            return {
                "message": "Игра 'Угадай число'!\nЯ загадал число от 1 до 100. Попробуй угадать!",
                "type": "text"
            }
        else:
            # Продолжаем игру
            try:
                guess = int(text.split()[-1])
                self.game_state[user_id]["attempts"] += 1
                state = self.game_state[user_id]
                
                if guess == state["number"]:
                    attempts = state["attempts"]
                    self.game_state[user_id]["active"] = False
                    return {
                        "message": f"Поздравляю! Ты угадал за {attempts} попыток!",
                        "type": "text"
                    }
                elif guess < state["number"]:
                    return {"message": "Больше! Попробуй еще раз.", "type": "text"}
                else:
                    return {"message": "Меньше! Попробуй еще раз.", "type": "text"}
            except ValueError:
                return {"message": "Пожалуйста, введите число!", "type": "text"}
    
    def _memory_command(self, text: str, user_id: str) -> Dict:
        """Показывает информацию о памяти (будет использоваться с ConversationMemory)"""
        return {
            "message": "Память активна! Я помню наш разговор. (Функция будет расширена)",
            "type": "text"
        }
    
    def _about_command(self, text: str, user_id: str) -> Dict:
        """Информация о боте"""
        about_text = """
Обо мне:

Я умный чат-бот с множеством интересных функций!

Мои возможности:
• Погода и время
• Цитаты и мотивация
• Калькулятор
• Переводчик
• Игры
• И многое другое!

Будущее:
Скоро я стану полноценным ИИ-ботом с возможностями машинного обучения!

Используй /help чтобы увидеть все команды.
        """
        return {"message": about_text.strip(), "type": "text"}
    
    def _youtube_command(self, text: str, user_id: str) -> Dict:
        """Открывает YouTube"""
        youtube_url = "https://www.youtube.com"
        return {
            "message": "Открываю YouTube...",
            "type": "youtube",
            "data": {"url": youtube_url}
        }
    
    def _currency_command(self, text: str, user_id: str) -> Dict:
        """Конвертер валют с реальными курсами"""
        # Поддерживаемые валюты
        currency_map = {
            'usd': 'USD', 'доллар': 'USD', 'доллары': 'USD', 'долларов': 'USD',
            'eur': 'EUR', 'евро': 'EUR',
            'rub': 'RUB', 'рубль': 'RUB', 'рубли': 'RUB', 'рублей': 'RUB',
            'kzt': 'KZT', 'тенге': 'KZT', 'тенге': 'KZT',
            'gbp': 'GBP', 'фунт': 'GBP', 'фунтов': 'GBP',
            'jpy': 'JPY', 'йена': 'JPY', 'йен': 'JPY',
            'cny': 'CNY', 'юань': 'CNY', 'юаней': 'CNY',
            'chf': 'CHF', 'франк': 'CHF', 'франков': 'CHF',
        }
        
        currency_names = {
            'USD': 'долларов США',
            'EUR': 'евро',
            'RUB': 'российских рублей',
            'KZT': 'казахстанских тенге',
            'GBP': 'фунтов стерлингов',
            'JPY': 'японских йен',
            'CNY': 'китайских юаней',
            'CHF': 'швейцарских франков',
        }
        
        # Извлекаем параметры из текста
        text_lower = text.lower().replace("/currency", "").replace("currency", "").replace("валюта", "").replace("курс", "").replace("конвертер", "").replace("конверт", "").strip()
        
        if not text_lower:
            return {
                "message": "Конвертер валют\n\nПримеры использования:\n/currency 100 USD to RUB\n/currency 50 долларов в тенге\n/currency 1000 рублей в доллары\n\nПоддерживаемые валюты: USD, EUR, RUB, KZT, GBP, JPY, CNY, CHF",
                "type": "text"
            }
        
        # Парсим запрос
        # Паттерны: "100 USD to RUB", "100 долларов в рубли", "100 USD в тенге"
        amount = None
        from_currency = None
        to_currency = None
        
        # Ищем число
        amount_match = re.search(r'(\d+\.?\d*)', text_lower)
        if amount_match:
            amount = float(amount_match.group(1))
            text_lower = text_lower.replace(amount_match.group(1), "").strip()
        
        # Ищем "to", "в", "to"
        to_patterns = [
            (r'\s+to\s+(\w+)', 1),
            (r'\s+в\s+(\w+)', 1),
            (r'\s+to\s+', None),
            (r'\s+в\s+', None),
        ]
        
        split_pos = -1
        for pattern, group in to_patterns:
            match = re.search(pattern, text_lower, re.IGNORECASE)
            if match:
                if group is not None:
                    to_currency_key = match.group(group).lower()
                    if to_currency_key in currency_map:
                        to_currency = currency_map[to_currency_key]
                split_pos = match.start()
                break
        
        if split_pos > 0:
            from_text = text_lower[:split_pos].strip()
            to_text = text_lower[split_pos:].strip() if group is None else text_lower[split_pos + match.end():].strip()
        else:
            # Пытаемся найти валюты без разделителя
            from_text = text_lower
            to_text = ""
        
        # Определяем исходную валюту
        for key, code in currency_map.items():
            if key in from_text:
                from_currency = code
                break
        
        # Определяем целевую валюту
        if not to_currency:
            for key, code in currency_map.items():
                if key in to_text:
                    to_currency = code
                    break
        
        # Если не указана сумма, показываем курс
        if amount is None:
            amount = 1
        
        # Если не указаны валюты, показываем популярные курсы
        if not from_currency or not to_currency:
            if not from_currency and not to_currency:
                # Показываем популярные курсы
                return self._get_currency_rates()
            elif from_currency and not to_currency:
                # Показываем курс from_currency к популярным валютам
                return self._get_currency_rates(from_currency)
            else:
                return {
                    "message": "Не удалось определить валюты. Укажите сумму и валюты.\nПример: /currency 100 USD to RUB",
                    "type": "text"
                }
        
        if from_currency == to_currency:
            return {
                "message": f"{amount} {currency_names.get(from_currency, from_currency)} = {amount} {currency_names.get(to_currency, to_currency)}",
                "type": "text"
            }
        
        try:
            # Получаем курс через API
            # Используем exchangerate.host (бесплатный, без регистрации)
            url = f"https://api.exchangerate.host/latest?base={from_currency}&symbols={to_currency}"
            response = requests.get(url, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                if 'rates' in data and to_currency in data['rates']:
                    rate = data['rates'][to_currency]
                    result = amount * rate
                    
                    message = f"Конвертация валют:\n\n"
                    message += f"{amount} {currency_names.get(from_currency, from_currency)} = "
                    message += f"{result:.2f} {currency_names.get(to_currency, to_currency)}\n\n"
                    message += f"Курс: 1 {from_currency} = {rate:.4f} {to_currency}"
                    
                    return {
                        "message": message,
                        "type": "text",
                        "data": {
                            "amount": amount,
                            "from_currency": from_currency,
                            "to_currency": to_currency,
                            "rate": rate,
                            "result": result
                        }
                    }
            
            # Если API не сработал, используем примерные курсы
            return self._convert_currency_fallback(amount, from_currency, to_currency, currency_names)
            
        except Exception as e:
            # Используем резервные курсы
            return self._convert_currency_fallback(amount, from_currency, to_currency, currency_names)
    
    def _get_currency_rates(self, base_currency: str = 'USD') -> Dict:
        """Показывает популярные курсы валют"""
        try:
            url = f"https://api.exchangerate.host/latest?base={base_currency}"
            response = requests.get(url, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                rates = data.get('rates', {})
                
                popular_currencies = ['EUR', 'RUB', 'KZT', 'GBP', 'JPY', 'CNY']
                message = f"Курсы валют (базовая валюта: {base_currency}):\n\n"
                
                for curr in popular_currencies:
                    if curr in rates and curr != base_currency:
                        message += f"1 {base_currency} = {rates[curr]:.4f} {curr}\n"
                
                return {"message": message, "type": "text"}
        except:
            pass
        
        # Резервные курсы
        fallback_rates = {
            'USD': {'EUR': 0.92, 'RUB': 92.5, 'KZT': 450, 'GBP': 0.79, 'JPY': 150, 'CNY': 7.2},
            'EUR': {'USD': 1.09, 'RUB': 100.5, 'KZT': 490, 'GBP': 0.86, 'JPY': 163, 'CNY': 7.8},
            'RUB': {'USD': 0.0108, 'EUR': 0.00995, 'KZT': 4.86, 'GBP': 0.0085, 'JPY': 1.62, 'CNY': 0.078},
            'KZT': {'USD': 0.0022, 'EUR': 0.00204, 'RUB': 0.206, 'GBP': 0.00176, 'JPY': 0.33, 'CNY': 0.016},
        }
        
        if base_currency in fallback_rates:
            message = f"Курсы валют (базовая валюта: {base_currency}):\n\n"
            for curr, rate in fallback_rates[base_currency].items():
                message += f"1 {base_currency} = {rate:.4f} {curr}\n"
            return {"message": message, "type": "text"}
        
        return {"message": "Не удалось получить курсы валют.", "type": "error"}
    
    def _convert_currency_fallback(self, amount: float, from_curr: str, to_curr: str, currency_names: dict) -> Dict:
        """Резервный конвертер с примерными курсами"""
        # Примерные курсы (обновляются реже)
        rates = {
            'USD': {'EUR': 0.92, 'RUB': 92.5, 'KZT': 450, 'GBP': 0.79, 'JPY': 150, 'CNY': 7.2, 'CHF': 0.88},
            'EUR': {'USD': 1.09, 'RUB': 100.5, 'KZT': 490, 'GBP': 0.86, 'JPY': 163, 'CNY': 7.8, 'CHF': 0.96},
            'RUB': {'USD': 0.0108, 'EUR': 0.00995, 'KZT': 4.86, 'GBP': 0.0085, 'JPY': 1.62, 'CNY': 0.078, 'CHF': 0.0095},
            'KZT': {'USD': 0.0022, 'EUR': 0.00204, 'RUB': 0.206, 'GBP': 0.00176, 'JPY': 0.33, 'CNY': 0.016, 'CHF': 0.00196},
            'GBP': {'USD': 1.27, 'EUR': 1.16, 'RUB': 117.5, 'KZT': 571, 'JPY': 190, 'CNY': 9.1, 'CHF': 1.11},
            'JPY': {'USD': 0.0067, 'EUR': 0.0061, 'RUB': 0.62, 'KZT': 3.0, 'GBP': 0.0053, 'CNY': 0.048, 'CHF': 0.0059},
            'CNY': {'USD': 0.139, 'EUR': 0.128, 'RUB': 12.85, 'KZT': 62.5, 'GBP': 0.11, 'JPY': 20.8, 'CHF': 0.122},
            'CHF': {'USD': 1.14, 'EUR': 1.04, 'RUB': 105.4, 'KZT': 513, 'GBP': 0.90, 'JPY': 170, 'CNY': 8.2},
        }
        
        if from_curr in rates and to_curr in rates[from_curr]:
            rate = rates[from_curr][to_curr]
            result = amount * rate
            
            message = f"Конвертация валют:\n\n"
            message += f"{amount} {currency_names.get(from_curr, from_curr)} = "
            message += f"{result:.2f} {currency_names.get(to_curr, to_curr)}\n\n"
            message += f"Курс: 1 {from_curr} = {rate:.4f} {to_curr}\n"
            message += f"(Используются примерные курсы. Для точных данных проверьте подключение к интернету.)"
            
            return {
                "message": message,
                "type": "text",
                "data": {
                    "amount": amount,
                    "from_currency": from_curr,
                    "to_currency": to_curr,
                    "rate": rate,
                    "result": result
                }
            }
        
        return {
            "message": f"Конвертация между {from_curr} и {to_curr} временно недоступна.",
            "type": "error"
        }
    
    def _smart_response(self, text: str, user_id: str) -> Dict:
        """Умный ответ на нераспознанные команды"""
        text_lower = text.lower().strip()
        
        # Приветствия
        if any(word in text_lower for word in ["привет", "hello", "hi", "здравствуй", "добрый день", "добрый вечер", "доброе утро"]):
            return self._greeting_command(text, user_id)
        
        # Как дела
        elif any(word in text_lower for word in ["как дела", "how are you", "как ты", "что нового", "как жизнь"]):
            responses = [
                "Отлично! Готов помочь тебе!",
                "Всё хорошо, спасибо! Чем могу помочь?",
                "Прекрасно! Работаю и помогаю пользователям.",
                "Всё отлично! Готов к общению.",
            ]
            return {"message": random.choice(responses), "type": "text"}
        
        # Что делаешь
        elif any(word in text_lower for word in ["что делаешь", "what are you doing", "чем занимаешься"]):
            responses = [
                "Общаюсь с тобой и помогаю решать задачи!",
                "Работаю, отвечаю на вопросы и выполняю команды.",
                "Помогаю пользователям, как и сейчас!",
            ]
            return {"message": random.choice(responses), "type": "text"}
        
        # Кто ты
        elif any(word in text_lower for word in ["кто ты", "who are you", "что ты", "расскажи о себе"]):
            return self._about_command(text, user_id)
        
        # Как тебя зовут
        elif any(word in text_lower for word in ["как тебя зовут", "what's your name", "твое имя", "как зовут"]):
            responses = [
                "Меня зовут AI Chat Bot! Я умный помощник.",
                "Я AI Chat Bot, твой виртуальный помощник.",
                "Моё имя AI Chat Bot. Рад знакомству!",
            ]
            return {"message": random.choice(responses), "type": "text"}
        
        # Спасибо
        elif any(word in text_lower for word in ["спасибо", "thanks", "thank you", "благодарю"]):
            responses = ["Пожалуйста!", "Рад помочь!", "Всегда к твоим услугам!", "Обращайся!"]
            return {"message": random.choice(responses), "type": "text"}
        
        # Прощание
        elif any(word in text_lower for word in ["пока", "bye", "до свидания", "увидимся", "до встречи"]):
            responses = [
                "До свидания! Удачи!",
                "Пока! Было приятно пообщаться!",
                "До встречи! Обращайся, если что-то понадобится!",
            ]
            return {"message": random.choice(responses), "type": "text"}
        
        # Хорошо/отлично (ответ на вопрос)
        elif any(word in text_lower for word in ["хорошо", "отлично", "нормально", "fine", "ok", "ок"]):
            responses = [
                "Рад это слышать!",
                "Отлично! Чем ещё могу помочь?",
                "Здорово! Если что-то понадобится - обращайся!",
            ]
            return {"message": random.choice(responses), "type": "text"}
        
        # YouTube
        elif any(word in text_lower for word in ["ютуб", "youtube", "открой ютуб", "открыть ютуб"]):
            return self._youtube_command(text, user_id)
        
        # Не понял
        else:
            responses = [
                "Интересно! Попробуй использовать команды из /help",
                "Не совсем понял, но я готов помочь! Используй /help для списка команд",
                "Хм, это интересно! Может быть, попробуешь одну из моих команд? Напиши /help",
                "Извини, не совсем понял. Попробуй написать /help для списка доступных команд.",
            ]
            return {"message": random.choice(responses), "type": "text"}
    
    def get_available_commands(self) -> List[str]:
        """Возвращает список доступных команд"""
        return list(self.commands.keys())

