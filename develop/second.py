import json
import requests
from bs4 import BeautifulSoup

def clean_title(text):
    text = text.strip()
    text = text.lstrip("·•●◆※→")
    return text
def fetch_news():
    url = "https://news.sinaqwer.com.cn/"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    try:
        r = requests.get(url, headers=headers, timeout = 10)
        r.encoding = "utf-8"
        soup = BeautifulSoup(r.text, "html.parser")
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
        if len(text) > 10 and "\n" not in text and text not in seen and link not in seen_urls:   
            seen.add(text)
            seen_urls.add(link)
            news_list.append({"title": text, "url": link})
    return news_list[:5]
def save_as_json(news_list):
    with open("news.json", "w",encoding="utf-8")as f:
        json.dump(news_list, f, ensure_ascii=False, indent=2)
if __name__ =="__main__":
    news = fetch_news()
    save_as_json(news)
    for n in news:
        print(n["title"])
        print("  ", n["url"])

    with open("news.txt", "w", encoding="utf-8") as f:
        for n in news:
            f.write(f"{n['title']}|{n['url']}\n---\n")
    print("\n已保存到 news.txt")
