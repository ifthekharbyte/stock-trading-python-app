import requests
import csv
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
api_key = os.getenv("POLYGON_API_KEY")

# Get all stock tickers
def get_all_tickers():
    tickers = []
    url = f"https://api.polygon.io/v3/reference/tickers?market=stocks&active=true&limit=1000&apiKey={api_key}"
    
    while url:
        print(f"Fetching... (Total so far: {len(tickers)})")
        response = requests.get(url)
        data = response.json()
        
        if 'results' in data:
            tickers.extend(data['results'])
            url = data.get('next_url')
            if url:
                url += f"&apiKey={api_key}"
        else:
            break
    
    return tickers

# Save to CSV
def save_to_csv(tickers):
    with open('stock_tickers.csv', 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=tickers[0].keys())
        writer.writeheader()
        writer.writerows(tickers)

# Main execution
if __name__ == "__main__":
    print("🔍 Fetching stock tickers from Polygon.io...")
    all_tickers = get_all_tickers()
    
    print(f"📊 Found {len(all_tickers)} tickers")
    print("� Saving to CSV...")
    
    save_to_csv(all_tickers)
    
    print("✅ Done! Saved to stock_tickers.csv")
    print(f"📄 First ticker: {all_tickers[0]['ticker']} - {all_tickers[0]['name']}")
