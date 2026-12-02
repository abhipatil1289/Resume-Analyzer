import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()


# Connect to MySQL
def get_connection():

    required_settings = ("DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME")
    missing_settings = [
        setting for setting in required_settings if not os.getenv(setting)
    ]

    if missing_settings:
        raise RuntimeError(
            "Missing required database environment variable(s): "
            + ", ".join(missing_settings)
        )

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return connection


# Store resume analysis
def save_analysis(
    candidate_name,
    resume_filename,
    job_role,
    job_description,
    resume_text,
    analysis_report
):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO resume_analysis
    (
        candidate_name,
        resume_filename,
        job_role,
        job_description,
        resume_text,
        analysis_report
    )
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        candidate_name,
        resume_filename,
        job_role,
        job_description,
        resume_text,
        analysis_report
    )

    cursor.execute(query, values)

    connection.commit()

    record_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return record_id