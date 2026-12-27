from flask import Flask, render_template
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

app.run(debug=True)