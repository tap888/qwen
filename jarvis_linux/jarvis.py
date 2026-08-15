#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JARVIS - Голосовой помощник для Linux Mint
В стиле Тони Старка
"""

import speech_recognition as sr
import pyttsx3
import datetime
import subprocess
import os
import re
import sys

class Jarvis:
    def __init__(self):
        # Инициализация распознавателя речи
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Настройка синтеза речи (движок eSpeak для Linux)
        self.engine = pyttsx3.init()
        self.setup_voice()
        
        # Настройка микрофона
        self.adjust_microphone()
        
        print("🤖 JARVIS готов к работе!")
        self.speak("Добро пожаловать, сэр. Системы онлайн и готовы к работе.")
    
    def setup_voice(self):
        """Настройка голоса и параметров речи"""
        voices = self.engine.getProperty('voices')
        
        # Попытка найти русский голос
        ru_voice = None
        for voice in voices:
            if 'russian' in voice.name.lower() or 'ru' in voice.id.lower():
                ru_voice = voice.id
                break
        
        if ru_voice:
            self.engine.setProperty('voice', ru_voice)
        
        # Параметры речи
        self.engine.setProperty('rate', 180)  # Скорость речи
        self.engine.setProperty('volume', 1.0)  # Громкость
    
    def adjust_microphone(self):
        """Калибровка микрофона под уровень шума"""
        print("🎤 Калибровка микрофона... Пожалуйста, помолчите 2 секунды.")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
            print("✅ Микрофон настроен")
    
    def speak(self, text):
        """Произносит текст вслух"""
        print(f"🗣️ JARVIS: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen(self):
        """Слушает и распознает речь"""
        try:
            with self.microphone as source:
                print("👂 Слушаю...")
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
            
            # Распознавание через Google Speech Recognition (бесплатно)
            text = self.recognizer.recognize_google(audio, language='ru-RU')
            print(f"📝 Вы сказали: {text}")
            return text.lower()
        
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            return None
        except sr.RequestError as e:
            print(f"❌ Ошибка сервиса распознавания: {e}")
            self.speak("Проблемы с подключением к сервису распознавания речи")
            return None
        except Exception as e:
            print(f"❌ Ошибка: {e}")
            return None
    
    def get_time(self):
        """Сообщает текущее время"""
        now = datetime.datetime.now()
        time_str = now.strftime("%H:%M")
        self.speak(f"Сейчас {time_str}")
    
    def get_date(self):
        """Сообщает текущую дату"""
        now = datetime.datetime.now()
        date_str = now.strftime("%d %B %Y, %A")
        self.speak(f"Сегодня {date_str}")
    
    def open_application(self, app_name):
        """Открывает приложения"""
        apps = {
            'браузер': ['firefox', 'google-chrome', 'chromium'],
            'терминал': ['gnome-terminal', 'konsole', 'xfce4-terminal'],
            'файлы': ['nautilus', 'nemo', 'dolphin'],
            'текстовый редактор': ['gedit', 'kate', 'mousepad'],
            'калькулятор': ['gnome-calculator', 'kcalc'],
            'музыка': ['rhythmbox', 'spotify', 'vlc'],
            'видео': ['vlc', 'celluloid', 'mpv'],
        }
        
        for key, commands in apps.items():
            if key in app_name:
                for cmd in commands:
                    try:
                        subprocess.Popen([cmd], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                        self.speak(f"Открываю {key}")
                        return True
                    except FileNotFoundError:
                        continue
        
        self.speak("Извините, не удалось найти это приложение")
        return False
    
    def search_web(self, query):
        """Поиск в интернете"""
        if not query:
            self.speak("Что именно искать, сэр?")
            return
        
        # Открываем браузер с поисковым запросом
        search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        browsers = ['firefox', 'google-chrome', 'chromium', 'brave']
        
        for browser in browsers:
            try:
                subprocess.Popen([browser, search_url])
                self.speak(f"Ищу информацию по запросу: {query}")
                return True
            except FileNotFoundError:
                continue
        
        self.speak("Браузер не найден")
        return False
    
    def system_info(self):
        """Информация о системе"""
        try:
            # Получаем информацию о системе
            result = subprocess.run(['uname', '-a'], capture_output=True, text=True)
            self.speak("Получаю информацию о системе")
            print(result.stdout)
            
            # Информация о памяти
            result = subprocess.run(['free', '-h'], capture_output=True, text=True)
            print(result.stdout)
            
            self.speak("Система работает стабильно, все показатели в норме")
        except Exception as e:
            self.speak("Не удалось получить информацию о системе")
    
    def shutdown_system(self):
        """Выключение компьютера"""
        self.speak("Вы уверены, что хотите выключить систему?")
        # В реальной реализации нужно подтверждение
        # subprocess.run(['shutdown', 'now'])
    
    def process_command(self, command):
        """Обработка команд"""
        if not command:
            return
        
        # Приветствия
        if any(word in command for word in ['привет', 'здравствуй', 'джарвис', 'включись']):
            responses = [
                "Приветствую, сэр",
                "Системы в норме, готов к работе",
                "Рад вас видеть, сэр",
                "Все системы функционируют нормально"
            ]
            import random
            self.speak(random.choice(responses))
        
        # Время
        elif 'время' in command or 'который час' in command:
            self.get_time()
        
        # Дата
        elif 'дата' in command or 'какое сегодня число' in command or 'день' in command:
            self.get_date()
        
        # Открытие приложений
        elif 'открой' in command or 'запусти' in command:
            # Извлекаем название приложения
            app_name = command.replace('открой', '').replace('запусти', '').strip()
            self.open_application(app_name)
        
        # Поиск в интернете
        elif 'найди' in command or 'поиск' in command or 'погугли' in command:
            query = command.replace('найди', '').replace('поиск', '').replace('погугли', '').strip()
            self.search_web(query)
        
        # Информация о системе
        elif 'система' in command or 'информация' in command or 'состояние' in command:
            self.system_info()
        
        # Погода (заглушка)
        elif 'погода' in command:
            self.speak("К сожалению, я пока не могу проверить погоду. Нужен доступ к API погодного сервиса")
        
        # Выход
        elif 'выход' in command or 'пока' in command or 'отбой' in command or 'выключись' in command:
            self.speak("Отключаюсь, сэр. Удачи!")
            return False
        
        # Нераспознанная команда
        else:
            self.speak("Команда не распознана. Повторите пожалуйста")
        
        return True
    
    def run(self):
        """Основной цикл работы"""
        self.speak("Ожидаю ваших команд")
        
        while True:
            try:
                command = self.listen()
                
                if command:
                    if not self.process_command(command):
                        break
                else:
                    print("⏳ Ожидание команды...")
            
            except KeyboardInterrupt:
                print("\n🛑 Прерывание работы")
                self.speak("Отключаюсь по команде пользователя")
                break
            except Exception as e:
                print(f"❌ Ошибка в основном цикле: {e}")
                continue


def check_dependencies():
    """Проверка установленных зависимостей"""
    print("🔍 Проверка зависимостей...")
    
    required_packages = ['speech_recognition', 'pyttsx3']
    missing = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)
    
    if missing:
        print(f"❌ Отсутствуют пакеты: {', '.join(missing)}")
        print("Установите их командой:")
        print(f"pip install {' '.join(missing)}")
        print("\nТакже для Linux Mint могут потребоваться системные пакеты:")
        print("sudo apt install python3-pyaudio espeak espeak-data libespeak-dev portaudio19-dev")
        return False
    
    print("✅ Все зависимости установлены")
    return True


if __name__ == "__main__":
    print("=" * 60)
    print("🤖 J.A.R.V.I.S. - Голосовой помощник для Linux Mint")
    print("   Just A Rather Very Intelligent System")
    print("=" * 60)
    
    if check_dependencies():
        try:
            jarvis = Jarvis()
            jarvis.run()
        except Exception as e:
            print(f"❌ Критическая ошибка при запуске: {e}")
            print("\nВозможные решения:")
            print("1. Проверьте подключение микрофона")
            print("2. Установите необходимые пакеты: sudo apt install python3-pyaudio espeak")
            print("3. Проверьте права доступа к микрофону")
    else:
        sys.exit(1)
