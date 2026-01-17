from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class Users(db.Model):
    __tablename__ = "Users"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(50), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    password = db.Column(db.String(20), nullable=False, unique=True)
    nickname = db.Column(db.String(20), nullable=False, unique=True)

    def __repr__(self):
        return f"<User {self.nickname}>"

