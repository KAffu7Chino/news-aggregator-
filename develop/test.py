import requests
def fetch_multi_pages(pages=3):
    all_news = []
    for i in range(1, pages +1):
        if i == 1 :
            url = "https://news.sina.com.cn/"
        else:
            url = f"https://news.sina.com.cn/index_{i}.shtml"
        print(url)

fetch_multi_pages()