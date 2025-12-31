from flask import Flask, render_template, request, redirect, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash
from helpers import apology, login_required

import sqlite3
import json as js

app = Flask(__name__)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

@app.route("/")
def home():
    return render_template("home.html")


# 專案列表 JSON
@app.route("/projects")
def projects():
    projects = js.loads(open("projects.json", encoding="utf-8").read())

    favorite_slugs = set()
    if "user_id" in session:
        conn = sqlite3.connect("users.db")
        db = conn.cursor()

        rows = db.execute(
            "SELECT project_slug FROM favorites WHERE user_id = ?",
            (session["user_id"],)
        ).fetchall()

        favorite_slugs = {row[0] for row in rows}
        conn.close()

    # annotate projects
    for p in projects:
        p["is_favorite"] = p["slug"] in favorite_slugs

    return render_template("projects.html", projects=projects)

# 關於我：
@app.route("/about")
def about():
    return render_template("about.html")

# 專案詳細頁
@app.route("/project/<slug>")
def project(slug):
    projects = js.loads(open("projects.json", encoding="utf-8").read())
    project = next(p for p in projects if p["slug"] == slug)

    is_fav = False
    if "user_id" in session:
        conn = sqlite3.connect("users.db")
        db = conn.cursor()
        is_fav = db.execute(
            "SELECT 1 FROM favorites WHERE user_id = ? AND project_slug = ?",
            (session["user_id"], slug)
        ).fetchone() is not None
        conn.close()

    return render_template(
        "project.html",
        project=project,
        is_favorite=is_fav
    )

# 登入
@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""
    db = sqlite3.connect("users.db")
    session.clear()
    if request.method == "POST":
        if not request.form.get("username"):
            return apology("must provide username", 400)

        elif not request.form.get("password"):
            return apology("must provide password", 400)

        cursor = db.execute(
            "SELECT * FROM users WHERE username = ?", (request.form.get("username"),)
        )
        rows = cursor.fetchall()

        if len(rows) != 1 or not check_password_hash(
            rows[0][2], request.form.get("password")
        ):
            return apology("invalid username and/or password", 400)

        session["user_id"] = rows[0][0]

        return redirect("/")

    else:
        return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    conn = sqlite3.connect("users.db")
    db = conn.cursor()

    if request.method == "POST":
        if not request.form.get("username"):
            return apology("must provide username", 400)
        elif not request.form.get("password"):
            return apology("must provide password", 400)
        elif not request.form.get("confirmation"):
            return apology("must confirm password", 400)
        elif request.form.get("password") != request.form.get("confirmation"):
            return apology("passwords do not match", 400)

        rows = db.execute(
            "SELECT * FROM users WHERE username = ?",
            (request.form.get("username"),)
        ).fetchall()

        if len(rows) != 0:
            return apology("username already exists", 400)

        hash = generate_password_hash(request.form.get("password"))

        db.execute(
            "INSERT INTO users (username, hash) VALUES (?, ?)",
            (request.form.get("username"), hash)
        )
        conn.commit()
        conn.close()

        return redirect("/login")

    else:
        return render_template("register.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")

@app.route("/favorites")
@login_required
def favorites():
    """Display favorite projects"""
    db = sqlite3.connect("users.db")
    fav = db.execute(
        "SELECT project_slug FROM favorites WHERE user_id = ?", (session["user_id"],)
    ).fetchall()
    projects = js.loads(open("projects.json", "r", encoding="utf-8").read())
    favorite_projects = [p for p in projects if p["slug"] in [f[0] for f in fav]]
    return render_template("favorites.html", projects=favorite_projects)

@app.route("/favorite/<slug>", methods=["POST"])
@login_required
def favorite(slug):
    conn = sqlite3.connect("users.db")
    db = conn.cursor()

    try:
        db.execute(
            "INSERT INTO favorites (user_id, project_slug) VALUES (?, ?)",
            (session["user_id"], slug)
        )
        conn.commit()
    except sqlite3.IntegrityError:
        # 已收藏（UNIQUE(user_id, project_slug) 會丟這個）
        pass

    conn.close()
    return redirect(f"/project/{slug}")

@app.route("/unfavorite/<slug>", methods=["POST"])
@login_required
def unfavorite(slug):
    conn = sqlite3.connect("users.db")
    db = conn.cursor()

    db.execute(
        "DELETE FROM favorites WHERE user_id = ? AND project_slug = ?",
        (session["user_id"], slug)
    )
    conn.commit()
    conn.close()
    return redirect(f"/favorites")
