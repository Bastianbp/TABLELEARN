from flask import Flask, render_template, g 
import sqlite3 
app = Flask(__name__,template_folder=".")
app.secret_key = "Hellouski"  # needed for sessions later

@app.route("/")
def home():
    return render_template("home.html")

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect("bistro.db")
        g.db.row_factory = sqlite3.Row  # rows behave like dicts
    return g.db

@app.teardown_appcontext
def close_db(error):
    db = g.pop("db", None)
    if db is not None:
        db.close()




if __name__ == "__main__":
    app.run(debug=True, port=5000)