import requests

# ===== 設定 =====
TELEGRAM_TOKEN = "8449585269:AAEkGiz6HQWEYJEp3NZ4VVmmLPzWDlq3hcY"   # 替換成你的 Bot Token
TELEGRAM_CHAT_ID = "-4903470049"   # 替換成你的 Chat ID
MESSAGE = "Hello！這是 Telegram Bot 測試訊息。✅"

# ===== 發送訊息函式 =====
def send_telegram(msg):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    try:
        response = requests.post(url, data={"chat_id": TELEGRAM_CHAT_ID, "text": msg})
        if response.status_code == 200:
            print("訊息已成功發送到 Telegram！")
        else:
            print(f"發送失敗，HTTP 狀態碼：{response.status_code}")
    except Exception as e:
        print(f"發送過程出現錯誤：{e}")

# ===== 主程式 =====
if __name__ == "__main__":
    send_telegram(MESSAGE)
