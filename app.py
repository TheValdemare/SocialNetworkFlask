from flask import Flask, render_template
from database import db
from registration import add_user
from authentication import info_user

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.register_blueprint(add_user, url_prefix="/user")
app.register_blueprint(info_user, url_prefix="/user")
db.init_app(app)

@app.route("/")
def main():
    return render_template("index.html")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)