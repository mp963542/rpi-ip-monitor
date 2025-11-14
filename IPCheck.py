import requests
import time
import os

BOT_TOKEN = "8449585269:AAEkGiz6HQWEYJEp3NZ4VVmmLPzWDlq3hcY"
CHAT_ID = "-4903470049"  # 記得要負號開頭


def get_public_ip():
    """取得對外 IP"""
    try:
        return requests.get("https://api.ipify.org").text.strip()
    except:
        return None


def send_telegram_message(text):
    """傳送訊息到 Telegram"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": text}

    try:
        requests.post(url, data=data)
    except Exception as e:
        print("Telegram 傳送失敗:", e)


def load_last_ip():
    """讀取上次 IP"""
    if os.path.exists("last_ip.txt"):
        with open("last_ip.txt", "r") as f:
            return f.read().strip()
    return None


def save_last_ip(ip):
    """保存新的 IP"""
    with open("last_ip.txt", "w") as f:
        f.write(ip)


def main():
    print("啟動對外 IP 監控中...")
    last_ip = load_last_ip()

    while True:
        current_ip = get_public_ip()

        if current_ip:
            print(f"[檢查] 目前 IP: {current_ip}")

            if current_ip != last_ip:
                msg = f"🔔 對外 IP 已變更！\n舊 IP：{last_ip}\n新 IP：{current_ip}"
                print(msg)
                send_telegram_message(msg)
                save_last_ip(current_ip)
                last_ip = current_ip
        else:
            print("無法取得 IP")

        time.sleep(3600)  # 每 5 分鐘檢查一次


if __name__ == "__main__":
    main()
