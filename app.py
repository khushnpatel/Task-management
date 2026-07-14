"""
Team Task Tracker
==================
A small Flask + MySQL app for assigning and tracking team tasks.

Author: Krishangee Handique
"""

import os
from functools import wraps

import pymysql
import pymysql.cursors
from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for, session, flash

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-key")

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "task_tracker"),
    "cursorclass": pymysql.cursors.DictCursor,
}


def get_db():
    return pymysql.connect(**DB_CONFIG)


def login_required(view_func):
    @wraps(view_func)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to continue.", "error")
            return redirect(url_for("login"))
        return view_func(*args, **kwargs)
    return wrapped


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        conn = get_db()
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    "SELECT * FROM users WHERE username = %s AND password = %s",
                    (username, password),
                )
                user = cursor.fetchone()
        finally:
            conn.close()

        if user:
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]
            return redirect(url_for("dashboard"))

        flash("Invalid username or password.", "error")

    return render_template("login.html")


@app.route("/dashboard")
@login_required
def dashboard():
    conn = get_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT t.id, t.title, t.status, e.name AS employee_name
                FROM tasks t
                JOIN employees e ON t.employee_id = e.id
                ORDER BY t.id DESC
            """)
            tasks = cursor.fetchall()

            cursor.execute("SELECT id, name FROM employees ORDER BY name")
            employees = cursor.fetchall()

            total = len(tasks)
            completed = sum(1 for t in tasks if t["status"] == "Completed")
            pending = total - completed
    finally:
        conn.close()

    stats = {"total": total, "completed": completed, "pending": pending}
    return render_template("dashboard.html", tasks=tasks, employees=employees, stats=stats)


@app.route("/tasks", methods=["POST"])
@login_required
def add_task():
    title = request.form.get("title", "").strip()
    employee_id = request.form.get("employee_id")

    if not title or not employee_id:
        flash("Task title and employee are required.", "error")
        return redirect(url_for("dashboard"))

    conn = get_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO tasks (title, employee_id, status) VALUES (%s, %s, 'Pending')",
                (title, employee_id),
            )
        conn.commit()
        flash("Task assigned successfully.", "success")
    finally:
        conn.close()

    return redirect(url_for("dashboard"))


@app.route("/tasks/<int:task_id>/complete", methods=["POST"])
@login_required
def complete_task(task_id):
    conn = get_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "UPDATE tasks SET status = 'Completed' WHERE id = %s", (task_id,)
            )
        conn.commit()
    finally:
        conn.close()

    return redirect(url_for("dashboard"))


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
