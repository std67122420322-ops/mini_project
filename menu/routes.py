from flask import Blueprint, render_template, session, redirect
import sqlite3

menu = Blueprint('menu', __name__, template_folder='templates')

def get_db():
    return sqlite3.connect("database.db")

# สร้าง table + กันเพิ่มซ้ำ
with get_db() as db:
    db.execute("""
    CREATE TABLE IF NOT EXISTS menu(
        id INTEGER PRIMARY KEY,
        name TEXT,
        price INTEGER
    )
    """)

    # เช็คก่อน insert
    check = db.execute("SELECT COUNT(*) FROM menu").fetchone()[0]
    if check == 0:
        db.execute("INSERT INTO menu(name,price) VALUES('ข้าวผัด',50)")
        db.execute("INSERT INTO menu(name,price) VALUES('กะเพราไก่',60)")
        db.commit()


@menu.route('/')
def index():
    
    if 'user' not in session:
        return redirect('/users/auth')

    db = get_db()
    items = db.execute("SELECT * FROM menu").fetchall()
    return render_template("menu/index.html", items=items)