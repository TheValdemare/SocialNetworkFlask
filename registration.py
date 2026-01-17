from flask import render_template, request, Blueprint
from database import db, Users

add_user = Blueprint("add_user", __name__)
@add_user.route("/add", methods=["GET", "POST"])
def add():
    error = None
    success = None

    if request.method == "POST":
        name = request.form.get("Name")
        age = request.form.get("Age")
        password = request.form.get("Password")
        nickname = request.form.get("Nickname")

        if_user = Users.query.filter_by(password=password).first()
        if if_user:
            error = "User is already registered"
        else:
            new_user = Users(name=name, age=age, password=password, nickname=nickname)
            db.session.add(new_user)
            db.session.commit()
            success = "Student has successfully registered"
    return render_template("add.html", error=error, success=success)
