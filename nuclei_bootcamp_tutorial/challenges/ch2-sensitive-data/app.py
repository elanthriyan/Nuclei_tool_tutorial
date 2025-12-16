from flask import Flask, Response

app = Flask(__name__)

@app.route("/config.json")
def config():
    return Response(
        '{"env":"prod","version":"1.2"}',
        mimetype="application/json"
    )

@app.route("/backup.env")
def backup():
    return "ENV=prod"

@app.route("/.env.production")
def env_prod():
    return Response(
        "DB_USER=elanthriyan\nDB_PASSWORD=Suba@123\nAPI_KEY=MYL241",
        mimetype="text/plain"
    )

app.run(host="0.0.0.0", port=8002)
