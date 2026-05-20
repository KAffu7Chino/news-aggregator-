import requests
from bs4 import BeautifulSoup

def fetch_news():
    url = "https://news.sina.com.cn/"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    r = requests.get(url, headers=headers)
    r.encoding = "utf-8"
    soup = BeautifulSoup(r.text, "html.parser")

    news_list = []
    for a in soup.find_all("a"):
        text = a.text.strip()
        if len(text) > 15:
            news_list.append(text)
    return news_list[:20]

news = fetch_news()
for n in news:
    print(n)

with open("news.txt", "w", encoding="utf-8") as f:
    for n in news:
        f.write(n + "\n")
print("\n已保存到 news.txt")
