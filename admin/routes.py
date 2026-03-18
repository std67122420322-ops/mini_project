from flask import Blueprint, render_template
import sqlite3

admin = Blueprint('admin', __name__, template_folder='templates')

def get_db():
    return sqlite3.connect("database.db")

@admin.route('/')
def dashboard():
    db = get_db()
    users = db.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    menu = db.execute("SELECT COUNT(*) FROM menu").fetchone()[0]
    return render_template("admin/dashboard.html", users=users, menu=menu)