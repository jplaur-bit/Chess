from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

DB = dict(host="127.0.0.1", user="chess",
          password="chess123", database="chess_db")

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/games")
def games():
    con = mysql.connector.connect(**DB)
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM games")
    rows = cur.fetchall()
    cur.close()
    con.close()
    return render_template("games.html", games=rows)

@app.route("/add", methods=["GET", "POST"])
def add():
    error = None
    if request.method == "POST":
        opening = request.form["opening"].strip()
        winner = request.form["winner"]
        try:
            white = int(request.form["white_rating"])
            black = int(request.form["black_rating"])
            turns = int(request.form["turns"])
        except ValueError:
            error = "Ratings and turns must be whole numbers."
        else:
            if not (100 <= white <= 3200 and 100 <= black <= 3200):
                error = "Ratings must be between 100 and 3200."
            elif turns < 1 or turns > 500:
                error = "Turns must be between 1 and 500."
            elif opening == "":
                error = "Please enter an opening."
            elif winner not in ("white", "black", "draw"):
                error = "Please choose a winner."

        if error is None:
            con = mysql.connector.connect(**DB)
            cur = con.cursor()
            cur.execute(
                "INSERT INTO games (white_rating, black_rating, opening, turns, winner) "
                "VALUES (%s, %s, %s, %s, %s)",
                (white, black, opening, turns, winner))
            con.commit()
            cur.close()
            con.close()
            return redirect("/games")

    return render_template("add.html", error=error, form=request.form)

app.run(debug=True)
