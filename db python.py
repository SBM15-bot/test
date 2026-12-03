import mysql.connector
from mysql.connector import Error

connection = None
cursor = None

try:
    # Database Connection
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="maybeimsexy",
        database="EmployeeDB"
    )

    if connection.is_connected():
        print("Database Connected Successfully!")

        cursor = connection.cursor()

        # 1. INSERT OPERATION
        print("\n========== 1. INSERT OPERATION ==========")

        cursor.execute("""
        INSERT INTO Departments (DepartmentName, Location)
        VALUES ('Testing', 'Mumbai')
        """)

        connection.commit()
        print("Data Inserted Successfully!")

        # 2. UPDATE OPERATION
        print("\n========== 2. UPDATE OPERATION ==========")

        cursor.execute("""
        UPDATE Departments
        SET Location = 'Pune'
        WHERE DepartmentName = 'Testing'
        """)

        connection.commit()
        print("Data Updated Successfully!")

        # 3. DELETE OPERATION
        print("\n========== 3. DELETE OPERATION ==========")

        cursor.execute("""
        DELETE FROM Departments
        WHERE DepartmentName = 'Testing'
        """)

        connection.commit()
        print("Data Deleted Successfully!")

        # 4. FETCH ALL OPERATION
        print("\n========== 4. FETCH ALL OPERATION ==========")

        cursor.execute("SELECT * FROM Departments")

        for row in cursor.fetchall():
            print(row)

        # 5. GROUP BY OPERATION
        print("\n========== 5. GROUP BY OPERATION ==========")

        cursor.execute("""
        SELECT Location, COUNT(*)
        FROM Departments
        GROUP BY Location
        """)

        for row in cursor.fetchall():
            print(row)

        # 6. ORDER BY OPERATION
        print("\n========== 6. ORDER BY OPERATION ==========")

        cursor.execute("""
        SELECT * FROM Departments
        ORDER BY DepartmentName ASC
        """)

        for row in cursor.fetchall():
            print(row)

        # 7. INNER JOIN OPERATION
        print("\n========== 7. INNER JOIN OPERATION ==========")

        cursor.execute("""
        SELECT Employees.FirstName,
               Employees.LastName,
               Departments.DepartmentName
        FROM Employees
        INNER JOIN Departments
        ON Employees.DepartmentID = Departments.DepartmentID
        """)

        for row in cursor.fetchall():
            print(row)

        # 8. LEFT JOIN OPERATION
        print("\n========== 8. LEFT JOIN OPERATION ==========")

        cursor.execute("""
        SELECT Employees.FirstName,
               Departments.DepartmentName
        FROM Employees
        LEFT JOIN Departments
        ON Employees.DepartmentID = Departments.DepartmentID
        """)

        for row in cursor.fetchall():
            print(row)

        # 9. RIGHT JOIN OPERATION
        print("\n========== 9. RIGHT JOIN OPERATION ==========")

        cursor.execute("""
        SELECT Employees.FirstName,
               Departments.DepartmentName
        FROM Employees
        RIGHT JOIN Departments
        ON Employees.DepartmentID = Departments.DepartmentID
        """)

        for row in cursor.fetchall():
            print(row)

except Error as e:
    print("Error occurred:", e)

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()

    print("\nDatabase Connection Closed!")