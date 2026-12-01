from flask import Flask, jsonify
import pyodbc

app = Flask(__name__)

SERVER = "localhost"
DATABASE = "ProjectAcademyLab"


def get_connection():
    connection = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={SERVER};"
        f"DATABASE={DATABASE};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
        "Connection Timeout=10;"
    )
    return connection


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Python API is running successfully!"
    })


@app.route("/students", methods=["GET"])
def get_students():
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                StudentID,
                FirstName,
                LastName
            FROM dbo.Students
            ORDER BY StudentID;
        """)

        rows = cursor.fetchall()

        students = []

        for row in rows:
            students.append({
                "StudentID": row.StudentID,
                "FirstName": row.FirstName,
                "LastName": row.LastName
            })

        cursor.close()
        connection.close()

        return jsonify({
            "success": True,
            "count": len(students),
            "students": students
        })

    except Exception as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 500

@app.route("/student-averages", methods=["GET"])
def get_student_averages():
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                s.StudentID,
                s.FirstName,
                s.LastName,
                COUNT(e.Score) AS CourseCount,
                CAST(AVG(e.Score) AS DECIMAL(10,2)) AS AverageScore
            FROM dbo.Students AS s
            LEFT JOIN dbo.Enrollments AS e
                ON s.StudentID = e.StudentID
            GROUP BY
                s.StudentID,
                s.FirstName,
                s.LastName
            ORDER BY AverageScore DESC;
        """)

        rows = cursor.fetchall()

        results = []

        for row in rows:
            results.append({
                "StudentID": row.StudentID,
                "FirstName": row.FirstName,
                "LastName": row.LastName,
                "CourseCount": row.CourseCount,
                "AverageScore": float(row.AverageScore)
                if row.AverageScore is not None else None
            })

        cursor.close()
        connection.close()

        return jsonify({
            "success": True,
            "count": len(results),
            "averages": results
        })

    except Exception as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)