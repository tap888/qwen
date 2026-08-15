#!/bin/bash
# Скрипт установки JARVIS для Linux Mint

echo "=========================================="
echo "🤖 Установка J.A.R.V.I.S. для Linux Mint"
echo "=========================================="

# Обновление репозиториев
echo "📦 Обновление репозиториев..."
sudo apt update

# Установка системных зависимостей
echo "📥 Установка системных зависимостей..."
sudo apt install -y python3-pip espeak espeak-data libespeak-dev portaudio19-dev python3-pyaudio python3-venv

# Установка Python пакетов
echo "📥 Установка Python пакетов..."
pip3 install --user speechrecognition pyttsx3

echo ""
echo "=========================================="
echo "✅ Установка завершена!"
echo "=========================================="
echo ""
echo "Для запуска выполните:"
echo "  python3 jarvis.py"
echo ""
echo "📖 Подробная документация в файле README.md"
echo ""
