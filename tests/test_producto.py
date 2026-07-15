import os
import unittest

# Forzar base de datos en archivo temporal para las pruebas unitarias
os.environ["DB_FILE"] = "test_inventario.db"

from src.db import inicializar_base_de_datos
from src.modelo import Producto
from src.dao import ProductoDAO
from src.servicio import InventarioService, StockInsuficienteError


class TestInventarioSistema(unittest.TestCase):
    def setUp(self):
        """
        Configura el entorno de prueba antes de cada test.
        Crea la base de datos y los objetos DAO y de Servicio.
        """
        # Asegurar que el archivo de pruebas previo no interfiera
        if os.path.exists("test_inventario.db"):
            try:
                os.remove("test_inventario.db")
            except PermissionError:
                pass
        inicializar_base_de_datos()
        self.dao = ProductoDAO()
        self.service = InventarioService(self.dao)

    def tearDown(self):
        """
        Limpia la base de datos eliminando el archivo temporal de pruebas.
        """
        if os.path.exists("test_inventario.db"):
            try:
                os.remove("test_inventario.db")
            except PermissionError:
                pass

    def test_creacion_y_venta_exito_happy_path(self):
        """
        Caso feliz: Registra un producto válido, lo busca en la base de datos
        y realiza una venta disminuyendo el stock correctamente.
        """
        # Registrar producto
        prod = self.service.registrar_producto("Teclado Mecanico", 85.50, 10)
        self.assertIsNotNone(prod.id)
        self.assertEqual(prod.nombre, "Teclado Mecanico")
        self.assertEqual(prod.precio, 85.50)
        self.assertEqual(prod.stock, 10)

        # Buscar por ID
        buscado = self.dao.buscar_por_id(prod.id)
        self.assertEqual(buscado.nombre, "Teclado Mecanico")
        self.assertEqual(buscado.stock, 10)

        # Realizar venta exitosa (vender 4, deben quedar 6)
        vendido = self.service.vender(prod.id, 4)
        self.assertEqual(vendido.stock, 6)

        # Confirmar en BD
        en_bd = self.dao.buscar_por_id(prod.id)
        self.assertEqual(en_bd.stock, 6)

    def test_precio_negativo_lanza_value_error(self):
        """
        Valida que intentar inicializar o asignar un precio menor o igual a 0
        a un producto lance un ValueError con el mensaje correcto.
        """
        # Prueba en constructor
        with self.assertRaises(ValueError) as context:
            Producto("Mouse Gamer", -50.0, 5)
        self.assertEqual(str(context.exception), "El precio debe ser mayor a 0")

        # Prueba en constructor con precio cero
        with self.assertRaises(ValueError) as context_cero:
            Producto("Alfombrilla", 0, 5)
        self.assertEqual(str(context_cero.exception), "El precio debe ser mayor a 0")

        # Prueba en setter
        prod = Producto("Monitor", 250.0, 3)
        with self.assertRaises(ValueError):
            prod.precio = -10

    def test_stock_negativo_lanza_value_error(self):
        """
        Valida que intentar inicializar o asignar un stock negativo lance un ValueError.
        """
        with self.assertRaises(ValueError):
            Producto("Audifonos", 49.99, -1)

        prod = Producto("Audifonos", 49.99, 10)
        with self.assertRaises(ValueError):
            prod.stock = -5

    def test_venta_excesiva_lanza_stock_insuficiente_error(self):
        """
        Valida que intentar vender más unidades de las disponibles en el stock
        lance la excepción customizada StockInsuficienteError.
        """
        # Registrar producto con stock de 3
        prod = self.service.registrar_producto("Audifonos Pro", 120.0, 3)

        # Intentar vender 10 unidades
        with self.assertRaises(StockInsuficienteError) as context:
            self.service.vender(prod.id, 10)
        
        # Validar mensaje de error
        self.assertIn("Stock insuficiente", str(context.exception))
        self.assertIn("Stock actual: 3", str(context.exception))

        # Validar que el stock en base de datos siga intacto (3 unidades)
        en_bd = self.dao.buscar_por_id(prod.id)
        self.assertEqual(en_bd.stock, 3)

    def test_venta_cantidad_invalida(self):
        """
        Valida que vender una cantidad menor o igual a 0 lance ValueError.
        """
        prod = self.service.registrar_producto("Mouse Pad", 10.0, 5)
        with self.assertRaises(ValueError):
            self.service.vender(prod.id, 0)
        with self.assertRaises(ValueError):
            self.service.vender(prod.id, -2)


if __name__ == "__main__":
    unittest.main()
