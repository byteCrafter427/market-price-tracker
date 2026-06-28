import requests
from bs4 import BeautifulSoup
import json

# --- CONFIGURATION ---
# Replace this with the Webhook URL you copied from your Discord channel settings
WEBHOOK_URL = 'https://discord.com/api/webhooks/1520760167442939997/STYndbz91Y__6HIEQj-FonBUOkKFXVG90q5nrTwkDSuf1svZA3uUx0yeec52kiDMQhwk'
TARGET_URL = 'https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops'
HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def monitor_market():
    # 1. Fetch the website content
    response = requests.get(TARGET_URL, headers=HEADERS)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # 2. Extract the product info (targeting the first laptop on this test site)
    listing = soup.find('div', class_='thumbnail')
    title = listing.find('a', class_='title').text.strip()
    price_text = listing.find('h4', class_='price').text.strip()
    
    # 3. Clean the data: Remove the '$' and convert to a number for math comparison
    price = float(price_text.replace('$', '').replace(',', ''))
    
    print(f"Checking: {title} | Current Price: ${price}")

    # 4. Logic: Only alert if the price is below a certain threshold
    if price < 1200.00:
        send_to_discord(title, price)
    else:
        print("Price target not met. Alert suppressed.")

def send_to_discord(product, price):
    payload = {
        "content": f"🚨 **MARKET ALERT** 🚨\nTarget detected: {product}\nPrice dropped to: ${price}\nSecure it here: {TARGET_URL}",
        "username": "PipelineBot"
    }
    response = requests.post(WEBHOOK_URL, data=json.dumps(payload), headers={'Content-Type': 'application/json'})
    
    if response.status_code == 204:
        print("Alert successfully routed to Discord!")
    else:
        print(f"Failed to send alert. Status code: {response.status_code}")

# Execute the pipeline
if __name__ == "__main__":
    monitor_market()