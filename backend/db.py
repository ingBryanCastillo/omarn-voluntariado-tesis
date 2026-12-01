import os
import pymysql
from pymysql.cursors import DictCursor

def get_connection():
    conn = pymysql.connect(
        host=os.environ.get("DB_HOST", "127.0.0.1"),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", ""),
        database=os.environ.get("DB_NAME", "omarn_voluntariado"),
        cursorclass=DictCursor
    )
    with conn.cursor() as cur:
        cur.execute("SET time_zone = '-06:00'")
    return conn
