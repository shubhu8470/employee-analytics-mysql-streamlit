import mysql.connector
import os
from dotenv import load_dotenv


# Load .env from the same folder as this file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_FILE = os.path.join(BASE_DIR, ".env")

load_dotenv(ENV_FILE)


def get_connection():

    password = os.getenv("DB_PASSWORD")

    if not password:
        raise ValueError(
            "DB_PASSWORD was not found in the .env file."
        )

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=password,
        database=os.getenv("DB_NAME", "employees")
    )

    return connection


def run_query(query, params=None):

    connection = get_connection()

    try:

        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            query,
            params or ()
        )

        result = cursor.fetchall()

        return result

    finally:

        cursor.close()
        connection.close()