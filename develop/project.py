import requests
from bs4 import BeautifulSoup
import json
import time
import random



urls =[
    "https://news.sina.com.cn/",
    "https://news.sina.com.cn/china/",
    "https://news.sina.com.cn/world/",
    "https://news.sina.com.cn/tech/",
]

def fetch_single(url):
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    try:
        r=requests.get(url,headers=headers,timeout=10)
        r.encoding = "utf-8"
        time.sleep(random.uniform(1, 3))
        soup = BeautifulSoup(r.text, "html.parser")
        soup.select(".news-item a, .main-content a[href*='/doc/']")
    except:
        print("network request failed, return an empity list")
        return []
    
    news_list = []
    seen = set()
    seen_urls = set()
    for a in soup.select("a[href^=http]"):
        text = a.text.strip()
        text = clean_title(text)
        link = a.get("href")
        if len(text)> 10 and "\n" not in text and text not in seen and link not in seen_urls:   
            seen.add(text)
            seen_urls.add(link)
            news_list.append({"title": text, "url": link})
    return news_list[:5]

def clean_title(text):
    text = text.strip()
    import re
    text = re.sub(r'^[·•●◆※→\s]+', '', text)  
    return text

def fetch_all():
    all_news = []
    seen_urls =set()
    for url in urls:
        news = fetch_single(url)
        for item in news:
            if item["url"] not in seen_urls:
                seen_urls.add(item["url"])
                all_news.append(item)
    return all_news

def save_as_json(news_list):
    with open("news.json", "w",encoding="utf-8")as f:
        json.dump(news_list, f, ensure_ascii=False, indent=2)

if __name__ =="__main__":
    news = fetch_all()
    save_as_json(news)
    for n in news:
        print(n["title"])
        print("  ", n["url"])

    with open("news.txt", "w", encoding="utf-8") as f:
        for n in news:
            f.write(f"{n['title']}|{n['url']}\n---\n")
    print("\n已保存到 news.txt")