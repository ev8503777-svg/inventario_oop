import os
import sqlite3
from contextlib import contextmanager
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

DB_FILE = os.getenv("DB_FILE", "inventario.db")

@contextmanager
def get_connection():
    """
    Context manager para obtener la conexión a la base de datos SQLite.
    Garantiza que la conexión se cierre correctamente al salir del bloque 'with',
    evitando fugas de memoria y bloqueos.
    """
    conn = sqlite3.connect(DB_FILE)
    try:
        yield conn
    finally:
        conn.close()

def inicializar_base_de_datos():
    """
    Crea la tabla 'productos' si no existe.
    """
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                precio REAL NOT NULL,
                stock INTEGER NOT NULL
            )
        """)
        conn.commit()
