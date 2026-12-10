import os
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    course = db.Column(db.String(100))

def create_app(db_url=None):
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = db_url or os.getenv(
        "DATABASE_URL", "sqlite:///students.db")
    db.init_app(app)
    with app.app_context():
        db.create_all()

    @app.route("/")                                   # VIEW
    def index():
        return render_template("index.html", students=Student.query.all(),
                               version=os.getenv("APP_VERSION", "1.0.0"))

    @app.route("/add", methods=["POST"])              # ADD
    def add():
        db.session.add(Student(name=request.form["name"],
                               email=request.form["email"],
                               course=request.form.get("course")))
        db.session.commit()
        return redirect(url_for("index"))

    @app.route("/update/<int:sid>", methods=["POST"]) # UPDATE
    def update(sid):
        s = db.get_or_404(Student, sid)
        s.name = request.form["name"]
        s.email = request.form["email"]
        s.course = request.form.get("course")
        db.session.commit()
        return redirect(url_for("index"))

    @app.route("/delete/<int:sid>", methods=["POST"]) # DELETE
    def delete(sid):
        db.session.delete(db.get_or_404(Student, sid))
        db.session.commit()
        return redirect(url_for("index"))

    return app

if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=5000)