from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/tips")
def tips():
    return render_template("tips.html")

@app.route("/invest")
def invest():
    return render_template("invest.html")

@app.route("/game")
def game():
    return render_template("game.html")

@app.route("/budget")
def budget():
    return render_template("budget.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
