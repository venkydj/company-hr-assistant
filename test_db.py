
import os
import psycopg
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read database configuration
connection = psycopg.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

print("Successfully connected to PostgreSQL!")

cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM employees")

result = cursor.fetchone()

print("Total employees:", result[0])

cursor.close()
connection.close()
