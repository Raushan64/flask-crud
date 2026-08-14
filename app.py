from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "password",
    "database": "employee_db"
}


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


# ---------------- HOME ----------------

@app.route("/")
def home():

    with get_connection() as conn, conn.cursor() as cursor:

        cursor.execute("SELECT * FROM employee")

        rows = cursor.fetchall()

    return render_template("index.html", rows=rows)


# ---------------- CREATE ----------------

@app.route("/add", methods=["POST"])
def add():

    sql = """
        INSERT INTO employee(name, salary, department)
        VALUES(%s,%s,%s)
    """

    values = (
        request.form["name"],
        request.form["salary"],
        request.form["department"]
    )

    with get_connection() as conn, conn.cursor() as cursor:

        cursor.execute(sql, values)

        conn.commit()

    return redirect(url_for("home"))


# ---------------- UPDATE ----------------

@app.route("/update/<int:id>", methods=["GET", "POST"])
def update(id):

    if request.method == "POST":

        sql = """
            UPDATE employee
            SET
                name=%s,
                salary=%s,
                department=%s
            WHERE id=%s
        """

        values = (
            request.form["name"],
            request.form["salary"],
            request.form["department"],
            id
        )

        with get_connection() as conn, conn.cursor() as cursor:

            cursor.execute(sql, values)

            conn.commit()

        return redirect(url_for("home"))

    with get_connection() as conn, conn.cursor() as cursor:

        cursor.execute(
            "SELECT * FROM employee WHERE id=%s",
            (id,)
        )

        employee = cursor.fetchone()

    return render_template(
        "update.html",
        employee=employee
    )


# ---------------- DELETE ----------------

@app.route("/delete/<int:id>")
def delete(id):

    with get_connection() as conn, conn.cursor() as cursor:

        cursor.execute(
            "DELETE FROM employee WHERE id=%s",
            (id,)
        )

        conn.commit()

    return redirect(url_for("home"))


# ---------------- MAIN ----------------

if __name__ == "__main__":
    app.run(debug=True)