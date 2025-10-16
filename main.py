from flask import Flask
from flask import render_template
from flask import request

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("index.html")

@app.route("/login", methods=["POST"])
def login():
    return render_template("login.html", name =request.form['name'], password = request.form['password'])


if __name__ == "__main__":
    app.run(debug=True)