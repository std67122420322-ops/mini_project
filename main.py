from flask import Flask, redirect
import os

app = Flask(__name__)
app.secret_key = "secret123"


os.makedirs("static/uploads", exist_ok=True)


from users.routes import users
from menu.routes import menu


app.register_blueprint(users, url_prefix="/users")
app.register_blueprint(menu, url_prefix="/menu")


@app.route('/')
def home():
    return redirect('/menu')

if __name__ == "__main__":
    app.run(debug=True)