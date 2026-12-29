from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

DB = dict(host="localhost", user="chess",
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
    if request.method == "POST":
        white = request.form["white_rating"]
        black = request.form["black_rating"]
        opening = request.form["opening"]
        turns = request.form["turns"]
        winner = request.form["winner"]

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

    return render_template("add.html")

app.run(debug=True)
                                                                                                                                                                                    