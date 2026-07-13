from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "ML Model Running"

if __name__ == "__main__":
    app.run()