import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

# 1. 移除 "Accept-Encoding"，讓 requests 自動處理壓縮/解壓縮
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
    "Accept-Language": "zh-TW,zh;q=0.9,en-US;q=0.8,en;q=0.7",
}

response = requests.get(url, headers=headers, timeout=10) 


# 2. 正確設定 UTF-8 編碼
response.encoding = 'utf-8'

# 3. 使用 BeautifulSoup 解析網頁
soup = BeautifulSoup(response.text, 'html.parser')

# 測試抓取前 5 本書的名稱與價格
books = soup.find_all('article', class_='product_pod')

for book in books[:5]:
    title = book.h3.a['title']
    price = book.find('p', class_='price_color').text
    print(f"書名: {title} | 價格: {price}")
#詳細解釋為什麼這樣寫：