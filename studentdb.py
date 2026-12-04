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
        database="shubham"
    )

    if connection.is_connected():
        print("Database Connected Successfully!")

        cursor = connection.cursor()

        # 1. INSERT OPERATION
        print("\n========== 1. INSERT OPERATION ==========")

        cursor.execute("""
        INSERT IGNORE INTO Departments (dept_id, dept_name)
        VALUES (%s, %s)
        """, (6, 'Testing'))

        connection.commit()
        if cursor.rowcount > 0:
            print("Data Inserted Successfully!")
        else:
            print("Data already exists (skipped).")

        # 2. UPDATE OPERATION
        print("\n========== 2. UPDATE OPERATION ==========")        
        

except Error as e:
    print("Error occured:", e)
    if connection is not None and connection.is_connected():
        connection.rollback()

finally:
    if cursor is not None:
        cursor.close()
    if connection is not None and connection.is_connected():
        connection.close()
        print("Database Connection Closed.")