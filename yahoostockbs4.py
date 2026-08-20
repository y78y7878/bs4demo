import requests
from bs4 import BeautifulSoup
from pprint import pprint

url = "https://tw.stock.yahoo.com/quote/2330.TW"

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

# pprint(soup.prettify())

# 4. 找到股票名稱和代號
stock_name_tag = soup.find('h1', class_="C($c-link-text) Fw(b) Fz(24px) Mend(8px) Whs(nw)")
print(f"股票名稱: {stock_name_tag.text}")

stock_price = soup.find('span', class_="Fz(32px) Fw(b) Lh(1) Mend(16px) D(f) Ai(c) C($c-trend-up)")
print(f"股票價格: {stock_price.text}")

stock_volume = soup.find_all('span', class_="Fz(16px) C($c-link-text) Mb(4px)")
print(f"股票成交量: {stock_volume[0].text}")

stock_PE = soup.find_all('span', class_="Fz(16px) C($c-link-text) Mb(4px)")
print(f"股票本益比: {stock_PE[1].text}")