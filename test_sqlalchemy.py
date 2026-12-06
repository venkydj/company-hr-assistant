
from sqlalchemy import text
from database import engine

try:
    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT COUNT(*) FROM employees")
        )

        employee_count = result.scalar()

        print("SQLAlchemy connection successful!")
        print("Total employees:", employee_count)

except Exception as error:
    print("Database connection failed:", error)

finally:
    engine.dispose()
