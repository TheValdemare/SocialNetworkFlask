from flask import Blueprint, render_template, request, redirect, url_for
from database import Users

info_user = Blueprint("info_user", __name__)

@info_user.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        password = request.form.get("Password")
        user = Users.query.filter_by(password=password).first()
        if user:
            return redirect(url_for("info_user.info", password=password))
        else:
            error = "Student not found"
    return render_template("login.html", error=error)

@info_user.route("/info/<password>")
def info(password):
    user = Users.query.filter_by(password=password).first()
    if user:
        return render_template("info.html", user=user)
    else:
        return redirect(url_for("info_user.login"))
