import sqlite3

def get_db_connection():
    """Возвращает новое соединение с БД."""
    conn = sqlite3.connect("data/data_base.db")
    conn.row_factory = sqlite3.Row  # чтобы можно было обращаться по имени колонки
    return conn