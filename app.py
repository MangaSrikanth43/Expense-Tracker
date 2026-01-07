from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db_connection():
    return sqlite3.connect("expense.db")

@app.route("/")
def home():
    return render_template("home.html", active_page="home")



@app.route("/expenses")
def view_expenses():
    category = request.args.get("category")

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT category FROM expenses")
    categories = sorted(set(row[0].strip().capitalize() for row in cur.fetchall()))

    if category and category != "All":
        cur.execute(
            "SELECT * FROM expenses WHERE LOWER(category) = LOWER(?)",
            (category,)
        )
        expenses = cur.fetchall()
    else:
        cur.execute("SELECT * FROM expenses")
        expenses = cur.fetchall()

    conn.close()

    return render_template(
        "expenses.html",
        expenses=expenses,
        categories=categories,
        selected_category=category,
        active_page="expenses"
    )


@app.route("/summary")
def summary():
    category = request.args.get("category")

    conn = get_db_connection()
    cur = conn.cursor()

    # fetch categories for dropdown
    cur.execute("SELECT category FROM expenses")
    categories = sorted(set(row[0].strip().capitalize() for row in cur.fetchall()))

    if category and category != "All":
        cur.execute(
            "SELECT SUM(amount) FROM expenses WHERE LOWER(category) = LOWER(?)",
            (category,)
        )
        total = cur.fetchone()[0]
    else:
        cur.execute("SELECT SUM(amount) FROM expenses")
        total = cur.fetchone()[0]

    conn.close()

    if total is None:
        total = 0

    return render_template(
        "summary.html",
        total=total,
        categories=categories,
        selected_category=category,
        active_page="summary"
    )



@app.route("/add", methods=["POST"])
def add_expense():
    amount = request.form["amount"]
    category = request.form["category"]
    date = request.form["date"]
    note = request.form["note"]

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO expenses (amount, category, date, note) VALUES (?, ?, ?, ?)",
        (amount, category, date, note)
    )
    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/edit/<int:id>")
def edit_expense(id):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM expenses WHERE id = ?", (id,))
    expense = cur.fetchone()

    conn.close()

    return render_template("edit.html", expense=expense, active_page="expenses")


@app.route("/update/<int:id>", methods=["POST"])
def update_expense(id):
    amount = request.form["amount"]
    category = request.form["category"]
    date = request.form["date"]
    note = request.form["note"]

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE expenses
        SET amount = ?, category = ?, date = ?, note = ?
        WHERE id = ?
    """, (amount, category, date, note, id))

    conn.commit()
    conn.close()

    return redirect("/")
    
@app.route("/delete/<int:id>")
def delete_expense(id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM expenses WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
