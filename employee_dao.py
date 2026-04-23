import sqlite3
from employee import Employee

class EmployeeDAO:
    def __init__(self):
        self.conn = sqlite3.connect("employee_db.db")
        self.create_table()

    def create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS employee (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            position TEXT,
            salary REAL,
            hire_date TEXT
        )
        """
        self.conn.execute(query)
        self.conn.commit()

    def insert(self, employee):
        query = "INSERT INTO employee (name, position, salary, hire_date) VALUES (?, ?, ?, ?)"
        cursor = self.conn.cursor()
        cursor.execute(query, (employee.name, employee.position, employee.salary, employee.hire_date))
        self.conn.commit()
        return cursor.lastrowid

    def get_by_id(self, id):
        query = "SELECT * FROM employee WHERE id = ?"
        cursor = self.conn.cursor()
        cursor.execute(query, (id,))
        row = cursor.fetchone()
        if row:
            return Employee(*row)
        return None

    def get_all(self):
        query = "SELECT * FROM employee"
        cursor = self.conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()
        return [Employee(*row) for row in rows]

    def update(self, employee):
        query = """
        UPDATE employee 
        SET name = ?, position = ?, salary = ?, hire_date = ?
        WHERE id = ?
        """
        self.conn.execute(query, (employee.name, employee.position, employee.salary, employee.hire_date, employee.id))
        self.conn.commit()

    def delete(self, id):
        query = "DELETE FROM employee WHERE id = ?"
        self.conn.execute(query, (id,))
        self.conn.commit()