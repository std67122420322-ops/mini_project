from flask import Blueprint, render_template, request, redirect, session
import sqlite3
import bcrypt

users = Blueprint('users', __name__, template_folder='templates')

def get_db():
    return sqlite3.connect("database.db")


with get_db() as db:
    db.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

@users.route('/auth', methods=['GET','POST'])
def auth():
    if request.method == 'POST':
        action = request.form.get('action')
        username = request.form['username']
        password = request.form['password']

        db = get_db()
        cur = db.cursor()

    
        if action == "register":
            hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
            try:
                cur.execute("INSERT INTO users(username,password) VALUES(?,?)",(username, hashed))
                db.commit()
            except:
                return "Username ซ้ำ!"

    
        if action == "login":
            user = cur.execute(
                "SELECT * FROM users WHERE username=?",
                (username,)
            ).fetchone()

            if user:
                if bcrypt.checkpw(password.encode(), user[2].encode()):
                    session['user'] = user[1]
                    return redirect('/menu')   

            return "Login ไม่ถูกต้อง"

    return render_template("users/auth.html")


@users.route('/logout')
def logout():
    session.clear()
    return redirect('/users/auth')