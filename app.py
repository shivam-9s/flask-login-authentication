from flask import Flask, render_template, request, redirect, session, url_for

app = Flask(__name__)

# Secret key for session login
app.secret_key = "mysecretkey"

# Dummy user database
USER_DATA = {
    "shivam": "1234",
    "admin": "admin"
}

# Home Route → Login Page
@app.route("/")
def login():
    return render_template("login.html")


# Login Form Handling
@app.route("/login", methods=["POST"])
def handle_login():
    username = request.form["username"]
    password = request.form["password"]

    # Check credentials
    if username in USER_DATA and USER_DATA[username] == password:
        session["user"] = username
        return redirect("/dashboard")
    else:
        return "❌ Invalid Username or Password"


# Dashboard Page (Protected)
@app.route("/dashboard")
def dashboard():
    if "user" in session:
        return render_template("dashboard.html", user=session["user"])
    else:
        return redirect("/")


# Logout Route
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
