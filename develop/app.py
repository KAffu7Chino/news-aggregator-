from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return"<h1>Hello, ginka</h1><p> this is my first web</p>"
@app.route("/soyo")
def soyo():
    return"<h1>soyo</h1><P> bass<P>"
app.run(debug = True)