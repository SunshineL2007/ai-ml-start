# web_scraper.py 简易网页数据爬虫
import requests
from bs4 import BeautifulSoup

def get_page_text(url):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    res = requests.get(url, headers=headers, timeout=10)
    res.encoding = "utf-8"
    soup = BeautifulSoup(res.text, "html.parser")

    title = soup.title.get_text(strip=True) if soup.title else "No Title"
    paras = [p.get_text(strip=True) for p in soup.find_all("p") if p.get_text(strip=True)]
    
    return title, paras

if __name__ == "__main__":
    # 可替换任意公开合规网页
    target_url = "https://example.com"
    title, paragraphs = get_page_text(target_url)
    
    print("网页标题：", title)
    print("\n正文内容节选：")
    for idx, text in enumerate(paragraphs[:5]):
        print(f"{idx+1}. {text}")
