from flask import Flask
app = Flask(__name__)

home = open("static/home.html")
sign = open("static/sign.html")
log = open("static/login.html")

@app.route("/")
def home_page():
    return home.read()

@app.route("/sign")
def sign_up():
    return sign.read()

@app.route("/login")
def login():
    return log.read()



if __name__ == "__main__":
    app.run()