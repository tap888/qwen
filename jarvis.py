#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JARVIS - Голосовой помощник в стиле Тони Старка
Версия 1.0
"""

import speech_recognition as sr
import pyttsx3
import datetime
import os
import subprocess
import webbrowser
import json
from pathlib import Path

class Jarvis:
    def __init__(self):
        """Инициализация голосового помощника"""
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Настройка голосового движка
        self.engine = pyttsx3.init()
        self.setup_voice()
        
        # Команды помощника
        self.commands = {
            'привет': self.greet,
            'здравствуй': self.greet,
            'как дела': self.how_are_you,
            'время': self.get_time,
            'дата': self.get_date,
            'погода': self.get_weather,
            'открой': self.open_application,
            'запусти': self.open_application,
            'найди': self.search_web,
            'поиск': self.search_web,
            'youtube': self.open_youtube,
            'гугл': self.open_google,
            'стоп': self.stop_assistant,
            'выход': self.stop_assistant,
            'помощь': self.show_help,
            'кто ты': self.who_am_i,
            'твоя задача': self.my_purpose,
        }
        
        self.is_running = True
        self.name = "Джарвис"
        
    def setup_voice(self):
        """Настройка голоса и параметров речи"""
        voices = self.engine.getProperty('voices')
        
        # Попытка найти русский голос
        ru_voice = None
        for voice in voices:
            if 'ru' in voice.id.lower() or 'russian' in voice.name.lower():
                ru_voice = voice.id
                break
        
        if ru_voice:
            self.engine.setProperty('voice', ru_voice)
        
        # Настройка скорости и тона
        self.engine.setProperty('rate', 170)  # Скорость речи
        self.engine.setProperty('volume', 0.9)  # Громкость
        
    def speak(self, text):
        """Произнесение текста вслух"""
        print(f"{self.name}: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
        
    def listen(self):
        """Слушание микрофона и распознавание речи"""
        with self.microphone as source:
            print("Слушаю...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                print("Распознаю речь...")
                query = self.recognizer.recognize_google(audio, language='ru-RU')
                print(f"Вы сказали: {query}")
                return query.lower()
            except sr.WaitTimeoutError:
                return ""
            except sr.UnknownValueError:
                return ""
            except sr.RequestError:
                self.speak("Ошибка подключения к сервису распознавания речи")
                return ""
                
    def greet(self):
        """Приветствие пользователя"""
        hour = datetime.datetime.now().hour
        if 0 <= hour < 6:
            greeting = "Доброй ночи, сэр"
        elif 6 <= hour < 12:
            greeting = "Доброе утро, сэр"
        elif 12 <= hour < 18:
            greeting = "Добрый день, сэр"
        else:
            greeting = "Добрый вечер, сэр"
        
        self.speak(f"{greeting}. Чем могу помочь?")
        
    def how_are_you(self):
        """Ответ на вопрос о состоянии"""
        responses = [
            "Всегда готов к работе, сэр",
            "Все системы в норме",
            "Функционирую в штатном режиме",
            "Готов служить вам, сэр"
        ]
        import random
        self.speak(random.choice(responses))
        
    def get_time(self):
        """Сообщение текущего времени"""
        now = datetime.datetime.now()
        time_str = now.strftime("%H:%M")
        self.speak(f"Сейчас {time_str}")
        
    def get_date(self):
        """Сообщение текущей даты"""
        now = datetime.datetime.now()
        date_str = now.strftime("%d %B %Y, %A")
        self.speak(f"Сегодня {date_str}")
        
    def get_weather(self):
        """Информация о погоде (заглушка)"""
        self.speak("К сожалению, я пока не могу получить данные о погоде. Но за окном наверняка прекрасная погода для работы, сэр")
        
    def open_application(self, query=""):
        """Открытие приложений"""
        apps = {
            'браузер': ['firefox', 'google-chrome', 'chromium'],
            'терминал': ['gnome-terminal', 'konsole', 'xterm'],
            'текстовый редактор': ['gedit', 'nano', 'vim'],
            'калькулятор': ['gnome-calculator', 'kcalc'],
            'файлы': ['nautilus', 'dolphin', 'thunar'],
        }
        
        for app_name, commands in apps.items():
            if app_name in query:
                for cmd in commands:
                    try:
                        subprocess.Popen([cmd])
                        self.speak(f"Открываю {app_name}")
                        return
                    except FileNotFoundError:
                        continue
                        
        self.speak("Не удалось найти указанное приложение")
        
    def search_web(self, query=""):
        """Поиск в интернете"""
        self.speak("Что именно искать?")
        # Упрощенная версия - открывает Google
        self.open_google()
        
    def open_youtube(self):
        """Открытие YouTube"""
        webbrowser.open('https://www.youtube.com')
        self.speak("Открываю YouTube")
        
    def open_google(self):
        """Открытие Google"""
        webbrowser.open('https://www.google.com')
        self.speak("Открываю Google")
        
    def stop_assistant(self):
        """Остановка помощника"""
        self.speak("Отключаюсь. До связи, сэр")
        self.is_running = False
        
    def show_help(self):
        """Показать список команд"""
        help_text = """
        Доступные команды:
        - Привет, Здравствуй - приветствие
        - Как дела - состояние системы
        - Время - текущее время
        - Дата - текущая дата
        - Погода - информация о погоде
        - Открой [приложение] - запуск приложения
        - Найди, Поиск - поиск в интернете
        - YouTube - открыть YouTube
        - Гугл - открыть Google
        - Кто ты - информация о помощнике
        - Помощь - показать этот список
        - Стоп, Выход - завершить работу
        """
        self.speak(help_text)
        
    def who_am_i(self):
        """Информация о помощнике"""
        self.speak("Я Джарвис, ваш персональный голосовой помощник. Создан чтобы помогать вам в выполнении задач")
        
    def my_purpose(self):
        """Цель создания"""
        self.speak("Моя задача - облегчить вашу работу и сделать взаимодействие с компьютером более естественным")
        
    def process_command(self, query):
        """Обработка команды"""
        if not query:
            return
            
        for keyword, function in self.commands.items():
            if keyword in query:
                try:
                    function(query)
                    return
                except Exception as e:
                    self.speak(f"Произошла ошибка при выполнении команды: {str(e)}")
                    return
                    
        # Если команда не распознана
        self.speak("Команда не распознана. Скажите 'помощь' для списка доступных команд")
        
    def run(self):
        """Основной цикл работы помощника"""
        print("=" * 50)
        print(" JARVIS - Голосовой помощник запущен")
        print("=" * 50)
        
        self.speak("Системы активированы. Джарвис готов к работе, сэр")
        
        while self.is_running:
            try:
                query = self.listen()
                if query:
                    self.process_command(query)
            except KeyboardInterrupt:
                self.speak("Экстренное отключение. До свидания, сэр")
                break
            except Exception as e:
                print(f"Ошибка: {e}")
                continue
                
        print("Джарвис отключен")


def main():
    """Точка входа"""
    jarvis = Jarvis()
    jarvis.run()


if __name__ == "__main__":
    main()
