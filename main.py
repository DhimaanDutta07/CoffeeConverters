from flask import Flask, send_from_directory, redirect, url_for, request, session
from flask_cors import CORS
import os

app = Flask(__name__)
app.secret_key = "supersecretkey"
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# --------------------
# SERVE HTML FILES
# --------------------

@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")

@app.route("/about")
def about():
    return send_from_directory(BASE_DIR, "about.html")

@app.route("/contact")
def contact():
    return send_from_directory(BASE_DIR, "contact.html")


# --------------------
# ADMIN AUTH
# --------------------

@app.route("/admin-auth", methods=["GET", "POST"])
def admin_auth():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "password123":
            session["admin_logged_in"] = True
            return redirect(url_for("admin"))
        else:
            return "Invalid credentials ❌"

    return send_from_directory(BASE_DIR, "admin-auth.html")


# --------------------
# PROTECTED ADMIN
# --------------------

@app.route("/admin")
def admin():
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_auth"))

    return send_from_directory(BASE_DIR, "admin.html")


# --------------------
# LOGOUT
# --------------------

@app.route("/logout")
def logout():
    session.pop("admin_logged_in", None)
    return redirect(url_for("home"))


# --------------------
# STATIC FILES (CSS/JS/IMAGES)
# --------------------

@app.route("/<path:filename>")
def static_files(filename):
    return send_from_directory(BASE_DIR, filename)


# --------------------
# RUN
# --------------------

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
