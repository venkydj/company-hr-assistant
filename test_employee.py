
from database import SessionLocal
from models import Employee

# Create database session
session = SessionLocal()

try:

    # Fetch all employees
    employees = session.query(Employee).limit(5).all()

    print("Employee records retrieved successfully!")

    for employee in employees:

        print(
            employee.employee_id,
            employee.full_name,
            employee.email,
            employee.department
        )

finally:

    session.close()
