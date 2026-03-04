"""
Скрипт для получения информации о файле через VirusTotal API.
Перед запуском:
1. Получить API-ключ на сайте VirusTotal.
2. Установить переменную окружения "VT_API_KEY" с API ключом:
    - Windows CMD: setx VT_API_KEY "ВАШ_API_KEY"
3. Запустить:
python vt_api_check.py
"""
import os
import requests
import json
import sys
# Получаем API-ключ из переменной окружения

API_KEY = os.getenv("VT_API_KEY")

if not API_KEY:
    print("Ошибка: API-ключ не найден.")
    print("Установите переменную окружения VT_API_KEY перед запуском скрипта.")
    sys.exit(1)

# Хеш файла для проверки (пример тестового файла)
FILE_HASH = "f20d9f2072bbeb6691c0f9c5099b01f3"

# URL запроса к VirusTotal API
url = f"https://www.virustotal.com/api/v3/files/{FILE_HASH}"

# Заголовки авторизации
headers = {
    "x-apikey": API_KEY
}

try:
    # Отправка GET-запроса к API
    response = requests.get(url, headers=headers)
    # Проверка статуса ответа
    if response.status_code == 200:
        data = response.json()
        print("Ответ от VirusTotal API:")
        print(json.dumps(data, indent=4))

    else:
        print("Ошибка запроса:", response.status_code)
        print(response.text)

except Exception as e:
    print("Ошибка выполнения запроса:", e)
