from flask import Blueprint, render_template

core = Blueprint('core', __name__, template_folder='templates')

@core.route('/')
def home():
    return render_template('core/index.html')