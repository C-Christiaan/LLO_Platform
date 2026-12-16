import os
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.environ["DB_HOST"]
DB_USER = os.environ["DB_USER"]
DB_PASSWORD = os.environ["DB_PASSWORD"]
DB_NAME = os.environ["DB_NAME"]

SECRET_KEY = "58087e7a1ddd3478cec748327a1f475b3d1b16e2dbcf36a3bb87c2f2fdb3f061"