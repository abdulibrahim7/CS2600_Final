from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from my Docker Flask app running on port 8080!\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

