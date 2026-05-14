from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "supersecretkey"

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def home():
    return redirect("/login")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db()

        # INTENTIONALLY VULNERABLE SQLi
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        user = conn.execute(query).fetchone()

        if user:
            session["user"] = user["username"]
            return redirect("/dashboard")

        return "Invalid credentials"

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/login")

    return render_template("dashboard.html", user=session["user"])

@app.route("/profile")
def profile():
    user_id = request.args.get("id")

    conn = get_db()

    # INTENTIONALLY VULNERABLE IDOR
    user = conn.execute(f"SELECT * FROM users WHERE id={user_id}").fetchone()

    return render_template("profile.html", user=user)

@app.route("/search")
def search():
    q = request.args.get("q", "")

    # INTENTIONALLY VULNERABLE XSS
    return f"<h1>Search Results for: {q}</h1>"

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
