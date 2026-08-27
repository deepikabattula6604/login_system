from flask import Flask, render_template, request
import os

app = Flask(__name__)

USER_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "users.txt"
)


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        with open(USER_FILE, "a") as file:
            file.write(username + "," + password + "\n")

        return render_template(
            "result.html",
            message="Registration successful!"
        )

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        try:
            with open(USER_FILE, "r") as file:

                for line in file:

                    saved_username, saved_password = line.strip().split(",")

                    if username == saved_username and password == saved_password:

                        return render_template(
                            "result.html",
                            message="Login successful! Welcome " + username
                        )

            return render_template(
                "result.html",
                message="Login failed! Invalid username or password."
            )

        except FileNotFoundError:

            return render_template(
                "result.html",
                message="No registered users found."
            )

    return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=True)