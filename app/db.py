import psycopg
from psycopg.rows import dict_row

DB_URL = "postgresql://postgres:postgres@localhost:5432/aurum_demo"


def get_connection():
    return psycopg.connect(DB_URL, row_factory=dict_row)