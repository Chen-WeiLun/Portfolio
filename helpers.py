import requests
import sqlite3

from flask import redirect, render_template, session
from functools import wraps


def apology(message, code=400):
    """Render message as an apology to user."""

    def escape(s):
        """
        Escape special characters.

        https://github.com/jacebrowning/memegen#special-characters
        """
        for old, new in [
            ("-", "--"),
            (" ", "-"),
            ("_", "__"),
            ("?", "~q"),
            ("%", "~p"),
            ("#", "~h"),
            ("/", "~s"),
            ('"', "''"),
        ]:
            s = s.replace(old, new)
        return s

    return render_template("apology.html", top=code, bottom=escape(message)), code


def login_required(f):
    """Decorate routes to require login."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)

    return decorated_function

def is_favorite(project_slug):
    """Check if the current user has favorited the given project."""

    if "user_id" not in session:
        return False

    conn = sqlite3.connect("users.db")
    db = conn.cursor()
    row = db.execute(
        "SELECT 1 FROM favorites WHERE user_id = ? AND project_slug = ?",
        (session["user_id"], project_slug)
    ).fetchone()
    conn.close()

    return row is not None
