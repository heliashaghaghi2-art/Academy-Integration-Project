
import pyodbc

SERVER = "localhost"
DATABASE = "ProjectAcademyLab"

try:
    connection = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={SERVER};"
        f"DATABASE={DATABASE};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
        "Connection Timeout=10;"
    )

    print("Connected to SQL Server successfully!")

    cursor = connection.cursor()

    cursor.execute("""
        SELECT 
            StudentID,
            FirstName,
            LastName
        FROM dbo.Students
    """)

    rows = cursor.fetchall()

    print("\nStudents List:")

    for row in rows:
        print(row)

    connection.close()

except Exception as error:
    print("Connection failed!")
    print(error)
