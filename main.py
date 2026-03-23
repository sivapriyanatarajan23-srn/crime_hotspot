from flask import Flask, render_template, request, redirect, session, url_for
import sys
import math

# Allow imports
sys.path.append(".")

# Project modules
from utils.config import DATA_PATH, MAP_OUTPUT
from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.visualization import generate_map

app = Flask(__name__)
app.secret_key = "super_secret_key"


# ==============================
# LOGIN USERS
# ==============================
users = {
    "admin": "admin123",
    "police": "1234"
}


# ==============================
# DISTANCE FUNCTION
# ==============================
def calculate_distance(lat1, lon1, lat2, lon2):
    return math.sqrt((lat1 - lat2)**2 + (lon1 - lon2)**2)


# ==============================
# LOGIN PAGE
# ==============================
@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username in users and users[username] == password:
            session["user"] = username
            return redirect(url_for("select"))
        else:
            return render_template("login.html", error="Invalid Username or Password")

    return render_template("login.html")


# ==============================
# LOCATION-BASED ANALYSIS
# ==============================
@app.route("/select", methods=["GET", "POST"])
def select():

    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        try:
            # 📍 USER INPUT LOCATION
            lat = request.form.get("lat")
            lon = request.form.get("lon")

            # 🔴 VALIDATION (VERY IMPORTANT)
            if not lat or not lon:
                return render_template("select.html", error="Please enter latitude and longitude")

            lat = float(lat)
            lon = float(lon)

            # LOAD DATA
            df = load_data(DATA_PATH)
            df = preprocess_data(df)

            # ======================
            # CALCULATE DISTANCE
            # ======================
            df["distance"] = df.apply(
                lambda row: calculate_distance(
                    lat, lon,
                    row["latitude"],
                    row["longitude"]
                ), axis=1
            )

            # ======================
            # TOP 10 NEAREST CRIMES
            # ======================
            nearest = df.sort_values(by="distance").head(10)

            # ======================
            # SAFETY PREDICTION
            # ======================
            high_risk_crimes = ["Robbery", "Assault", "Murder"]

            count_high = nearest["crime_type"].isin(high_risk_crimes).sum()

            result = "UNSAFE" if count_high >= 5 else "SAFE"

            # ======================
            # GENERATE MAP
            # ======================
            generate_map(
                nearest,
                MAP_OUTPUT,   # should be: static/crime_hotspot_map.html
                user_location=[lat, lon],
                result=result
            )

            # ======================
            # SEND TO RESULT PAGE
            # ======================
            return render_template(
                "result.html",
                result=result,
                lat=lat,
                lon=lon,
                crimes=nearest.to_dict(orient="records")
            )

        except Exception as e:
            return f"❌ Error: {str(e)}"

    return render_template("select.html")


# ==============================
# LOGOUT
# ==============================
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


# ==============================
# RUN APP
# ==============================
if __name__ == "__main__":
    app.run(debug=True)