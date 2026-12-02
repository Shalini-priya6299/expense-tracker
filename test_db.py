import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

conn = mysql.connector.connect(
    host=os.environ.get("DB_HOST", "localhost"),
    user=os.environ.get("DB_USER", "root"),
    password=os.environ.get("DB_PASSWORD"),
    database=os.environ.get("DB_NAME", "expense_tracker"),
    port=int(os.environ.get("DB_PORT", 3306)),
)

if conn.is_connected():
    print("Connected to MySQL successfully!")

conn.close()