from flask import Blueprint, session, redirect, render_template
import sqlite3

orders = Blueprint('orders', __name__, template_folder='templates')

def get_db():
    return sqlite3.connect("database.db")

with get_db() as db:
    db.execute("""
    CREATE TABLE IF NOT EXISTS orders(
        id INTEGER PRIMARY KEY,
        username TEXT,
        menu_id INTEGER,
        status TEXT
    )
    """)

@orders.route('/add/<int:id>')
def add(id):
    if 'user' not in session:
        return redirect('/users/auth')

    db = get_db()
    db.execute("INSERT INTO orders(username,menu_id,status) VALUES(?,?,?)",
              (session['user'], id, 'pending'))
    db.commit()
    return redirect('/orders/list')

@orders.route('/list')
def list_orders():
    db = get_db()
    data = db.execute("SELECT * FROM orders").fetchall()
    return render_template("orders/list.html", orders=data)

# เปลี่ยนสถานะ
@orders.route('/status/<int:id>/<status>')
def status(id, status):
    db = get_db()
    db.execute("UPDATE orders SET status=? WHERE id=?",(status, id))
    db.commit()
    return redirect('/orders/list')