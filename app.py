from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Smart Result BD API Running"

@app.route("/result", methods=["POST"])
def result():
    roll = request.form.get("roll")
    reg = request.form.get("reg")
    board = request.form.get("board")
    year = request.form.get("year")

    return f"""Roll: {roll}
Registration: {reg}
Board: {board}
Year: {year}
API Working Successfully"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
