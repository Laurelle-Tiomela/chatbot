
import os
import psycopg2
from dotenv import load_dotenv


load_dotenv()


def get_connection():
    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    return connection



def test_connection():
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT version();")
        version = cursor.fetchone()

        print("Connexion à PostgreSQL réussie !")
        print("Version PostgreSQL :", version[0])

        cursor.close()
        connection.close()

    except Exception as error:
        print("Erreur de connexion :", error)


if __name__ == "__main__":
    test_connection()

