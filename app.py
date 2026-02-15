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

if __name__ == "__main__":
    app.run()
