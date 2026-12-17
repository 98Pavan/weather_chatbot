import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("DATABASE_URL")

if not url:
    print("DATABASE_URL not found. Check your .env file.")
else:
    try:
        with psycopg.connect(url) as conn:
            version = conn.execute("SELECT version()").fetchone()
            print("Connected!")
            print(version[0])
    except Exception as error:
        print("Connection failed:", type(error).__name__)