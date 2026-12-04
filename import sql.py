# import mysql.connector

# # Connect to MySQL
# mydb = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="maybeimsexy"
# )

# print("MySQL Connected Successfully!")

# # Create cursor
# mycursor = mydb.cursor()

# # Create database
# mycursor.execute("CREATE DATABASE college")

# print("Database Created Successfully!")

# mycursor.close()
# mydb.close()




# import mysql.connector

# # Connect to database
# mydb = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="maybeimsexy",
#     database="college"
# )

# print("Database Connected Successfully!")

# mycursor = mydb.cursor()

# # Create table
# mycursor.execute("""
# CREATE TABLE students (
#     id INT PRIMARY KEY,
#     name VARCHAR(50),
#     age INT,
#     city VARCHAR(50)
# )
# """)

# print("Table Created Successfully!")

# mycursor.close()
# mydb.close()




import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="maybeimsexy",
    database="college"
)

mycursor = mydb.cursor()

mycursor.execute("DROP TABLE students")

print("Table Dropped Successfully!")

mydb.commit()

mycursor.close()
mydb.close()