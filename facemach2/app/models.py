from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(80),
        unique=True,
        nullable=False
    )

    photo = db.Column(
        db.String(255),
        nullable=False
    )

    rating = db.Column(
        db.Integer,
        default=1200,
        nullable=False
    )