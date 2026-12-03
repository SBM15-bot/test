import mysql.connector
from mysql.connector import Error


def connect_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            database="employeedb",
            user="root",
            password="maybeimsexy",
        )
        if conn.is_connected():
            print("Connected to MySQL database")
            return conn
    except Error as err:
        print("Connection Error:", err)
    return None


def show_table(cols, data):
    rows = [["" if x is None else str(x) for x in r] for r in data]
    widths = [max([len(c)] + [len(r[i]) for r in rows]) for i, c in enumerate(cols)]
    line = "+" + "+".join("-" * (w + 2) for w in widths) + "+"

    print(line)
    print("| " + " | ".join(c.ljust(widths[i]) for i, c in enumerate(cols)) + " |")
    print(line)
    for r in rows:
        print("| " + " | ".join(r[i].ljust(widths[i]) for i in range(len(cols))) + " |")
    print(line)


def show_tables(conn):
    cur = conn.cursor()
    cur.execute("SHOW TABLES")
    print("\nTables in Database:")
    show_table(["Table Name"], cur.fetchall())
    cur.close()


def insert_dept(conn):
    cur = conn.cursor()
    cur.executemany(
        "INSERT IGNORE INTO Departments (DepartmentName, Location) VALUES (%s, %s)",
        [("Research & Development", "Hyderabad")],
    )
    conn.commit()
    print(f"\n{cur.rowcount} new department(s) inserted.")

    cur.execute("SELECT DepartmentID, DepartmentName, Location FROM Departments ORDER BY DepartmentID")
    print("\nCurrent Departments:")
    show_table(["Dept ID", "Department Name", "Location"], cur.fetchall())
    cur.close()


def group_by_dept(conn):
    cur = conn.cursor()
    cur.execute("""
        SELECT
            d.DepartmentID,
            d.DepartmentName,
            d.Location,
            COUNT(e.EmployeeID),
            COALESCE(AVG(e.Salary), 0)
        FROM Departments d
        LEFT JOIN Employees e ON d.DepartmentID = e.DepartmentID
        GROUP BY d.DepartmentID, d.DepartmentName, d.Location
        ORDER BY d.DepartmentID
    """)
    rows = [
        (d_id, name, loc, emp_cnt, f"{float(avg_sal):.2f}")
        for d_id, name, loc, emp_cnt, avg_sal in cur.fetchall()
    ]
    print("\nEmployees Grouped by Department:")
    show_table(["Dept ID", "Department Name", "Location", "Employees", "Avg Salary"], rows)
    cur.close()


def main():
    print("Starting script...")
    conn = connect_db()
    if not conn:
        return

    try:
        show_tables(conn)
        insert_dept(conn)
        group_by_dept(conn)
    except Error as err:
        print("Error:", err)
        conn.rollback()
    finally:
        if conn.is_connected():
            conn.close()
        print("\nDatabase Connection Closed!")


if __name__ == "__main__":
    main()