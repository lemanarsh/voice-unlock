from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/unlock")
def unlock():
    key = request.args.get("key")
    if key == "VOICE_OK_123":
        return redirect(url_for("unlocked"))
    return "❌ Access Denied"

@app.route("/unlocked")
def unlocked():
    return render_template("unlocked.html")

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
