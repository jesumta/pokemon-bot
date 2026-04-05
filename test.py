import time
import requests 
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

WEBHOOK_URL = "https://discord.com/api/webhooks/1490431031352889577/mS_V24OKXrgbAKFIAQHa2xqGjgNVgfUBm1gC3qN5jopqm6hB4uYIPAxdzB2LRK7Itt4u"

url = "https://www.target.com/p/pok-233-mon-trading-card-game-scarlet-38-violet-8212-destined-rivals-elite-trainer-box/-/A-94300069#lnk=sametab"

last_status = None

def send_discord_notification(message):
    data = {"content": message}
    requests.post(WEBHOOK_URL, json=data)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

while True:
    driver.get(url)
    time.sleep(5)

    text = driver.find_element("tag name", "body").text.lower()

    if "add to cart" in text:
        current_status = "✅ IN STOCK!"
    
    else:
        current_status = "❌ OUT OF STOCK!"

    if current_status != last_status:
        print(f"Status changed to: {current_status}")
        send_discord_notification(f"Pokemon Cards status changed to {current_status}")
        last_status = current_status

    else:
        print(f"No change: {current_status}")

    print("Checking again in 5 minutes...")
    time.sleep(3)


