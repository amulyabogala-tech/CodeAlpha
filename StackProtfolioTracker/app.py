from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create Database
def create_table():
    conn = sqlite3.connect("portfolio.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS stocks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        quantity INTEGER,
        buy_price REAL
    )
    """)

    conn.commit()
    conn.close()

create_table()

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/add", methods=["GET","POST"])
def add():

    if request.method=="POST":

        company=request.form["company"]
        quantity=request.form["quantity"]
        buy_price=request.form["buy_price"]

        conn=sqlite3.connect("portfolio.db")
        cur=conn.cursor()

        cur.execute("INSERT INTO stocks(company,quantity,buy_price) VALUES(?,?,?)",
                    (company,quantity,buy_price))

        conn.commit()
        conn.close()

        return redirect("/portfolio")

    return render_template("add_stock.html")


@app.route("/portfolio")
def portfolio():

    conn=sqlite3.connect("portfolio.db")
    cur=conn.cursor()

    cur.execute("SELECT * FROM stocks")
    stocks=cur.fetchall()

    conn.close()

    total=0

    for stock in stocks:
        total+=stock[2]*stock[3]

    return render_template("portfolio.html",
                           stocks=stocks,
                           total=total)


@app.route("/delete/<int:id>")
def delete(id):

    conn=sqlite3.connect("portfolio.db")
    cur=conn.cursor()

    cur.execute("DELETE FROM stocks WHERE id=?",(id,))

    conn.commit()
    conn.close()

    return redirect("/portfolio")


if __name__=="__main__":
    app.run(debug=True)