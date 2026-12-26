import time
from google import genai

client = genai.Client(api_key="AQ.Ab8RN6JaHk2olOHcCwy9Ef72VuWTbNy5HnrPfhcUboRjHNVSTw")

for attempt in range(3):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents="Привет! Напиши одно короткое предложение для проверки связи.",
        )
        print("Ответ:", response.text)
        break
    except Exception as e:
        if "503" in str(e) and attempt < 2:
            print("Сервер перегружен, жду 3 секунды и повторяю...")
            time.sleep(3)
        else:
            print("Ошибка:", e)
            break
