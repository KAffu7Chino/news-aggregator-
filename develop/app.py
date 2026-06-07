from flask import Flask
from project import fetch_all

app = Flask(__name__)

@app.route("/")
def home():
    news = fetch_all()
    html = """
      <style>
        body { font-family: sans-serif; max-width: 700px; margin: 30px auto; padding: 0 20px; background: #f5f5f5; }
        h1 { color: #333; border-bottom: 2px solid #ddd; padding-bottom: 10px; }
        li { margin: 10px 0; }
        a { color: #1a73e8; text-decoration: none; }
        a:hover { text-decoration: underline; }
    </style>
    <h1> news set</h1><ui>
    """
    for item in news:
        html += f"<li><a href= '{item['url']}'>{item['title']}</a></li>"
    html+= "</ul>"
    return html
@app.route("/soyo")
def soyo():
    return"<h1>soyo</h1><P> bass</P>"
app.run(debug = True)