from flask import Flask
app = Flask(__name__)

home = open("static/home.html")
sign = open("static/sign.html")

@app.route("/")
def home_page():
    return home.read()

@app.route("/about")
def sign_up():
    return sign.read()

if __name__ == "__main__":
    app.run()