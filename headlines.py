import requests
from bs4 import BeautifulSoup

URL = "https://economictimes.indiatimes.com/markets"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

try:
    page = requests.get(URL, headers=headers, timeout=10)
    # 1. Check status code before parsing anything
    page.raise_for_status()
except requests.RequestException as e:
    print(f"Error fetching the page: {e}")
    exit(1)

soup = BeautifulSoup(page.text, "html.parser")

# 2. Find all headline links using the common itemprop="url" attribute we inspected
items = soup.find_all("li", attrs={"itemprop": "itemListElement"})

headlines = []
seen = set()

for item in items:
    text = item.get_text(strip=True)
    # 3. Skip empty or duplicate entries
    if text and text not in seen:
        seen.add(text)
        headlines.append(text)
    if len(headlines) == 5:
        break

# 4. Handle fewer than 5 headlines gracefully and print numbered 1 to 5
if not headlines:
    print("No headlines found. The page structure might have changed or requires JavaScript.")
else:
    if len(headlines) < 5:
        print(f"Note: Only {len(headlines)} headline(s) were found.\n")
    for i, headline in enumerate(headlines, 1):
        print(f"{i}. {headline}")