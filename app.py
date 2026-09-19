from flask import Flask, render_template, request, redirect, url_for, session
import pickle
import json
import os

app = Flask(__name__)

# Secret key for login sessions
app.secret_key = "heart_prediction_secret_key"


# ---------------------------------------------------
# FILE PATHS
# ---------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "heart_model.pkl")
ACCURACY_PATH = os.path.join(BASE_DIR, "accuracy.txt")
USERS_PATH = os.path.join(BASE_DIR, "users.json")


# ---------------------------------------------------
# LOAD MACHINE LEARNING MODEL
# ---------------------------------------------------

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)


# ---------------------------------------------------
# LOAD MODEL ACCURACY
# ---------------------------------------------------

with open(ACCURACY_PATH, "r") as file:
    accuracy = float(file.read())


# ---------------------------------------------------
# USER FILE FUNCTIONS
# ---------------------------------------------------

def load_users():

    if not os.path.exists(USERS_PATH):
        return []

    with open(USERS_PATH, "r") as file:
        return json.load(file)


def save_users(users):

    with open(USERS_PATH, "w") as file:
        json.dump(users, file, indent=4)


# ---------------------------------------------------
# HOME PAGE
# ---------------------------------------------------

@app.route("/")
def home():

    if "username" in session:
        return redirect(url_for("dashboard"))

    return render_template("index.html")


# ---------------------------------------------------
# REGISTER
# ---------------------------------------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        users = load_users()

        # Check whether email already exists
        for user in users:

            if user["email"] == email:

                return render_template(
                    "register.html",
                    error="Email already registered!"
                )

        # Add new user
        users.append({
            "username": username,
            "email": email,
            "password": password
        })

        save_users(users)

        return redirect(url_for("login"))

    return render_template("register.html")


# ---------------------------------------------------
# LOGIN
# ---------------------------------------------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        users = load_users()

        for user in users:

            if (
                user["email"] == email
                and user["password"] == password
            ):

                session["username"] = user["username"]
                session["email"] = user["email"]

                return redirect(url_for("dashboard"))

        return render_template(
            "login.html",
            error="Invalid email or password!"
        )

    return render_template("login.html")


# ---------------------------------------------------
# DASHBOARD
# ---------------------------------------------------

@app.route("/dashboard")
def dashboard():

    if "username" not in session:

        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        username=session["username"],
        accuracy=round(accuracy * 100, 2)
    )


# ---------------------------------------------------
# PREDICTION PAGE
# ---------------------------------------------------

@app.route("/prediction")
def prediction():

    if "username" not in session:

        return redirect(url_for("login"))

    return render_template("prediction.html")


# ---------------------------------------------------
# MAKE PREDICTION
# ---------------------------------------------------

@app.route("/predict", methods=["POST"])
def predict():

    if "username" not in session:

        return redirect(url_for("login"))

    try:

        age = float(request.form["age"])
        sex = float(request.form["sex"])
        cp = float(request.form["cp"])
        trestbps = float(request.form["trestbps"])
        chol = float(request.form["chol"])
        fbs = float(request.form["fbs"])
        restecg = float(request.form["restecg"])
        thalach = float(request.form["thalach"])
        exang = float(request.form["exang"])
        oldpeak = float(request.form["oldpeak"])
        slope = float(request.form["slope"])
        ca = float(request.form["ca"])
        thal = float(request.form["thal"])

        input_data = [[
            age,
            sex,
            cp,
            trestbps,
            chol,
            fbs,
            restecg,
            thalach,
            exang,
            oldpeak,
            slope,
            ca,
            thal
        ]]

        prediction_value = model.predict(input_data)[0]

        if prediction_value == 1:

            result = "Heart Disease Detected"

            message = (
                "The model predicts a possible presence "
                "of heart disease."
            )

        else:

            result = "No Heart Disease Detected"

            message = (
                "The model predicts no heart disease "
                "based on the entered values."
            )

        return render_template(
            "result.html",
            result=result,
            message=message
        )

    except Exception as e:

        return render_template(
            "prediction.html",
            error=str(e)
        )


# ---------------------------------------------------
# ACCURACY PAGE
# ---------------------------------------------------

@app.route("/accuracy")
def accuracy_page():

    if "username" not in session:

        return redirect(url_for("login"))

    return render_template(
        "accuracy.html",
        accuracy=round(accuracy * 100, 2)
    )


# ---------------------------------------------------
# LOGOUT
# ---------------------------------------------------

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("home"))


# ---------------------------------------------------
# RUN APPLICATION
# ---------------------------------------------------

if __name__ == "__main__":

    app.run(debug=True)