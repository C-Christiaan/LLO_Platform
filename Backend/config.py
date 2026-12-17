import os
from pathlib import Path

from dotenv import load_dotenv

connection_env = Path(__file__).with_name("connection.env")
if connection_env.is_file():
    load_dotenv(connection_env)
else:
    load_dotenv()

DB_HOST = os.environ["DB_HOST"]
DB_PORT = int(os.environ.get("DB_PORT", "3306"))
DB_USER = os.environ["DB_USER"]
DB_PASSWORD = os.environ["DB_PASSWORD"]
DB_NAME = os.environ["DB_NAME"]
