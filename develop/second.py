import requests
from bs4 import BeautifulSoup

r = requests. get("https://www.bing.com/news")
soup = BeautifulSoup(r.text, "html.parser")

for a  in soup.find_all("a"):
    text = a.text.strip()
    if len(text)> 10:
        print(text)