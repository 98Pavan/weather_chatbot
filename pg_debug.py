import os
from urllib.parse import urlparse

import psycopg
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("DATABASE_URL")

if not url:
    print("DATABASE_URL not found")
    raise SystemExit

parts = urlparse(url)

print("Starts with postgresql:// :", url.startswith("postgresql://") or url.startswith("postgres://"))
print("Host:", parts.hostname)
print("Port:", parts.port)
print("User:", parts.username)
print("Database:", parts.path)
print("Password length:", len(parts.password) if parts.password else 0)
print("Square brackets left in string:", "[" in url or "]" in url)
print("Has spaces or quotes:", " " in url or '"' in url or "'" in url)

try:
    with psycopg.connect(url, connect_timeout=10) as conn:
        print("Connected!")
except Exception as error:
    print("Error type:", type(error).__name__)
    print("Error message:", str(error).splitlines()[0] if str(error) else "")