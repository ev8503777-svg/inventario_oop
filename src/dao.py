import sqlite3
from src.db import get_connection
from src.modelo import Producto

class ProductoDAO:
    def guardar(self, producto: Producto) -> int:
        """
        Guarda un nuevo producto en la base de datos.
        Asigna el ID autogenerado al objeto producto.
        """
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)",
                    (producto.nombre, producto.precio, producto.stock)
                )
                conn.commit()
                producto.id = cursor.lastrowid
                return producto.id
        except sqlite3.Error as e:
            print(f"Error de base de datos en ProductoDAO.guardar: {e}")
            raise

    def buscar_por_id(self, producto_id: int) -> Producto:
        """
        Busca un producto por su ID en la base de datos.
        Retorna una instancia de Producto o None si no se encuentra.
        """
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "SELECT id, nombre, precio, stock FROM productos WHERE id = ?",
                    (producto_id,)
                )
                row = cursor.fetchone()
                if row:
                    return Producto(id=row[0], nombre=row[1], precio=row[2], stock=row[3])
                return None
        except sqlite3.Error as e:
            print(f"Error de base de datos en ProductoDAO.buscar_por_id: {e}")
            raise

    def buscar_todos(self) -> list:
        """
        Busca todos los productos registrados en la base de datos.
        """
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT id, nombre, precio, stock FROM productos")
                rows = cursor.fetchall()
                return [Producto(id=row[0], nombre=row[1], precio=row[2], stock=row[3]) for row in rows]
        except sqlite3.Error as e:
            print(f"Error de base de datos en ProductoDAO.buscar_todos: {e}")
            raise

    def actualizar(self, producto: Producto):
        """
        Actualiza los datos de un producto en la base de datos.
        """
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "UPDATE productos SET nombre = ?, precio = ?, stock = ? WHERE id = ?",
                    (producto.nombre, producto.precio, producto.stock, producto.id)
                )
                conn.commit()
                if cursor.rowcount == 0:
                    raise ValueError(f"No se encontró el producto con ID {producto.id} para actualizar.")
        except sqlite3.Error as e:
            print(f"Error de base de datos en ProductoDAO.actualizar: {e}")
            raise
