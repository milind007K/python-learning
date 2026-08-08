#1.mport SQLite Module
import sqlite3
#------------------------------------------------------------------------------------------------------------------------
#2.Create or Connect to a Database                        Explanation:
                                                                    #If company.db exists → it connects
conn = sqlite3.connect('employee.db')                               #If not → Python creates the database

#------------------------------------------------------------------------------------------------------------------------

#3.Create a Cursor Object : A cursor is used to execute SQL commands.
cursor = conn.cursor()
#------------------------------------------------------------------------------------------------------------------------

#4.Create a Table
cursor.execute("""
CREATE TABLE employees1 (
    id INTEGER PRIMARY KEY,
    name TEXT,
    salary INTEGER
)
""")

#------------------------------------------------------------------------------------------------------------------------

#5.Insert Data into Table
cursor.execute("INSERT INTO employees VALUES (1, 'Rahul', 50000)")
cursor.execute("INSERT INTO employees VALUES (2, 'Aman', 45000)")
        #Save changes:
conn.commit()

#------------------------------------------------------------------------------------------------------------------------

#6.Retrieve Data (SELECT Query)
cursor.execute("SELECT * FROM employees")

rows = cursor.fetchall()

for row in rows:
    print(row)
#------------------------------------------------------------------------------------------------------------------------

#7.Update data
cursor.execute("UPDATE employees SET salary = 55000 WHERE id = 1")
conn.commit()

#-----------------------------------------------------------------------------------------------------------------------

#8.Delete Data
cursor.execute("UPDATE employees SET salary = 55000 WHERE id = 1")
conn.commit()

#-----------------------------------------------------------------------------------------------------------------------

#9.Close the Connection
conn.close()

#-----------------------------------------------------------------------------------------------------------------------

#10.Complete Example
import sqlite3

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS employees (id INTEGER, name TEXT, salary INTEGER)")

cursor.execute("INSERT INTO employees VALUES (1,'Rahul',50000)")

cursor.execute("SELECT * FROM employees")

for row in cursor.fetchall():
    print(row)

conn.commit()
conn.close()

#-----------------------------------------------------------------------------------------------------------------------

#11.Advantages of SQLite :
                    #1.Built into Python
                    #2.No server required
                    #3.Lightweight and fast
                    #4.Good for small applications

#-----------------------------------------------------------------------------------------------------------------------