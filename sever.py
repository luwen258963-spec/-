# 文件名：server.py
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def add():
    a = int(request.args.get("a"))
    b = int(request.args.get("b"))
    return jsonify({"result": a + b})

if __name__ == "__main__":
    app.run(debug=True)
