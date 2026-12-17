import os
import platform
from datetime import datetime

from flask import Flask, jsonify, request

app = Flask(__name__)
app.json.ensure_ascii = False


@app.route("/")
def index():
    return """
    <h1>Лабораторная работа №1</h1>
    <p>Flask-приложение работает.</p>
    <ul>
        <li><a href="/api/info">/api/info</a></li>
        <li><a href="/api/sum?a=2&b=3">/api/sum?a=2&b=3</a></li>
    </ul>
    """


@app.route("/api/info")
def info():
    return jsonify(
        student="Шуневич А.И.",
        group="362201",
        python=platform.python_version(),
        date=datetime.now().strftime("%d.%m.%Y %H:%M:%S"),
    )


@app.route("/api/sum")
def summa():
    a = request.args.get("a", 0, type=float)
    b = request.args.get("b", 0, type=float)
    return jsonify(a=a, b=b, result=a + b)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
