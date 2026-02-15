import sqlite3

con = sqlite3.connect("dbstudent.db")
print("student database created successfully")

con.execute(
    "create table tbl_student (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL, address TEXT NOT NULL)")
print("Table created successfully")
con.close()

