from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///students.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# ORM Model
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    tel = db.Column(db.String(20), nullable=False)
    age = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f"<Student {self.email}>"

# READ – list students
@app.route("/")
def index():
    students = Student.query.all()
    return render_template("index.html", students=students)

# CREATE
@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        student = Student(
            email=request.form["email"],
            tel=request.form["tel"],
            age=int(request.form["age"]),
        )
        db.session.add(student)
        db.session.commit()
        return redirect(url_for("index"))

    return render_template("add_edit.html", student=None)


# UPDATE
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):
    student = Student.query.get_or_404(id)

    if request.method == "POST":
        student.email = request.form["email"]
        student.tel = request.form["tel"]
        student.age = int(request.form["age"])
        db.session.commit()
        return redirect(url_for("index"))

    return render_template("add_edit.html", student=student)


# DELETE
@app.route("/delete/<int:id>")
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for("index"))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
