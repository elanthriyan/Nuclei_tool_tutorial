from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome"

@app.route("/admin/config")
def admin():
    return "debug=true\nmode=production"

app.run(host="0.0.0.0", port=8001)
