from flask import Flask, render_template, request, redirect, url_for
import psycopg2
import os

app = Flask(__name__)

# Database connection details
DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "employee_details")
DB_USER = os.getenv("DB_USER", "flask_app")
DB_PASS = os.getenv("DB_PASS", "test123")

def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )

@app.route("/")
def home():
    return "<h2>Welcome! Visit <a href='/students'>/students</a> to see details.</h2>"

@app.route("/students")
def get_students():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, department, role FROM students;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return render_template("students.html", students=rows)

@app.route("/add_student", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form["name"]
        department = request.form["department"]
        role = request.form["role"]

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO students (name, department, role) VALUES (%s, %s, %s);",
                    (name, department, role))
        conn.commit()
        cur.close()
        conn.close()

        return redirect(url_for("get_students"))

    return render_template("add_student.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7000)
