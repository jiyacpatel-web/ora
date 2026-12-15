from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)


def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="django_user",
        password="django12345",
        database="ora_db",
        port=3306
    )


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/events")
def events():
    return render_template("event.html")


@app.route("/alumni")
def alumni_directory():
    return render_template("alumni.html")


@app.route("/community")
def community():
    return render_template("community.html")


@app.route("/support")
def support():
    return render_template("support.html")


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/membership", methods=["GET", "POST"])
def membership():
    if request.method == "POST":
        first_name = request.form.get("first_name")
        last_name = request.form.get("last_name")
        email = request.form.get("email")
        phone = request.form.get("phone")
        batch_year = request.form.get("batch_year")
        profession = request.form.get("profession")
        city = request.form.get("city")
        country = request.form.get("country")
        membership_type = request.form.get("membership_type")
        reason = request.form.get("reason")

        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO students_membershiprequest
            (first_name, last_name, email, phone, batch_year, profession,
             city, country, membership_type, reason, status, saved_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
        """, (
            first_name,
            last_name,
            email,
            phone,
            batch_year,
            profession,
            city,
            country,
            membership_type,
            reason,
            "pending"
        ))

        conn.commit()
        cursor.close()
        conn.close()

        return render_template("form_submitted.html", success=True)

    return render_template("membership.html")


if __name__ == "__main__":
    app.run(debug=True, port=5004)