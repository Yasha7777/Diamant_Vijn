import sys
import requests

if len(sys.argv) != 4:
    print("Usage: python script.py file.txt BOT_TOKEN CHAT_ID")
    sys.exit(1)

file_path = sys.argv[1]
bot_token = sys.argv[2]
chat_id = sys.argv[3]

try:
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read().strip()
except Exception as e:
    print(f"Ошибка чтения файла: {e}")
    sys.exit(1)

url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
params = {'chat_id': chat_id, 'text': text}

response = requests.post(url, params=params)

if response.status_code != 200:
    print(f"Ошибка отправки: {response.text}")
else:
    print("Текст отправлен успешно!")
