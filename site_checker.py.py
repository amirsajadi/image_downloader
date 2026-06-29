import requests
import time

websites = [
    "https://google.com",
    "https://github.com",
    "https://stackoverflow.com"
]

def check_websites():
    for url in websites:
        try:
            response = requests.get(url, timeout=5)
            status = "✅ آنلاین" if response.status_code == 200 else f"⚠️ مشکل: {response.status_code}"
            print(f"{url}: {status}")
        except:
            print(f"{url}: ❌ آفلاین یا قابل دسترسی نیست")

if __name__ == "__main__":
    while True:
        print("\n--- بررسی وضعیت سایت‌ها ---")
        check_websites()
        time.sleep(30)  # هر ۳۰ ثانیه یک بار