from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

def get_openrouter_api_key():
    return os.getenv("OPENROUTER_API_KEY")

def get_db_config():
    return {
        "host": os.getenv("DB_HOST"),
        "database": os.getenv("DB_NAME"),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "port": os.getenv("DB_PORT"),
        "sslmode": "require"
    }

def get_pdf_path():
    return os.getenv("PDF_PATH")
