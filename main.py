from flask import Flask
app = Flask(__name__)

f = open("index.html")

@app.route("/")
def hello_world():
    return f.read()

if __name__ == "__main__":
    app.run()