import requests
import time

TOKEN = "8366000746:AAEdegQ83DpTTuWLQrzKo2PqUIH4BxCy8NE"
CHAT_ID = "1986479972"
TARGET_WILAYA = "Sidi Bel Abbès"

API_URL = "https://adhahi.dz/api/v1/public/wilaya-quotas"

CHECK_INTERVAL = 3


def send_telegram(msg):
    url = "https://api.telegram.org/bot" + TOKEN + "/sendMessage"
    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": msg
    })


print("Starting checker...")

try:
    while True:
        print("Checking...")

        headers = {
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/json",
            "Cookie": "cookiesession1=678A3E444C2D4EC7EA548B50F7EE7A71; i18next=ar",
            "Referer": "https://adhahi.dz/register"
        }

        response = requests.get(API_URL, headers=headers)

        if response.status_code != 200:
            print("Blocked or error:", response.text)
            time.sleep(CHECK_INTERVAL)
            continue

        data = response.json()

        for wilaya in data:
            name_fr = wilaya.get("wilayaNameFr", "")
            name_ar = wilaya.get("wilayaNameAr", "")
            available = wilaya.get("available", False)

            if (TARGET_WILAYA.lower() in name_fr.lower()) or (TARGET_WILAYA in name_ar):
                if available:
                    print("AVAILABLE!")
                    send_telegram("🚨 " + name_fr + " IS AVAILABLE! REGISTER NOW!")
                    break
                else:
                    print(name_fr + " not available")

        time.sleep(CHECK_INTERVAL)

except KeyboardInterrupt:
    print("\nStopped by user.")
