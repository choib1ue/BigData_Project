from flask import Flask, render_template

app = Flask(__name__)

@app.get("/")
def index():
    return "[빅데이터] 한국외국어대학교 언어인지과학과 202103571 최푸른"

@app.get("/hw1")
def hw1():
    return render_template("hw1.html", title="Flask 템플릿 연결")

if __name__ == "__main__":
    app.run()