from employee import Employee
from employee_dao import EmployeeDAO

def main():
    dao = EmployeeDAO()

    # CREATE
    emp = Employee(name="John Doe", position="Developer", salary=50000, hire_date="2024-01-01")
    emp_id = dao.insert(emp)
    print(f"Inserted employee with ID: {emp_id}")

    # READ BY ID
    employee = dao.get_by_id(emp_id)
    print("Get by ID:", employee)

    # READ ALL
    employees = dao.get_all()
    print("\nAll employees:")
    for e in employees:
        print(e)

    # UPDATE
    employee.name = "John Updated"
    employee.salary = 60000
    dao.update(employee)
    print("\nUpdated employee:", dao.get_by_id(emp_id))

    #DELETE
    dao.delete(emp_id)
    print("\nAfter deletion:", dao.get_by_id(emp_id))


if __name__ == "__main__":
    main()