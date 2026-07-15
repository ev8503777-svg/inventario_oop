from src.dao import ProductoDAO
from src.modelo import Producto

class StockInsuficienteError(Exception):
    """
    Excepción de negocio lanzada cuando se intenta realizar una venta
    de un producto que supera la cantidad disponible en stock.
    Hereda directamente de Exception para modelar un error de lógica de negocio.
    """
    def __init__(self, mensaje: str):
        super().__init__(mensaje)


class InventarioService:
    def __init__(self, dao: ProductoDAO):
        """
        Constructor que recibe el DAO para inyección de dependencias.
        """
        self.dao = dao

    def registrar_producto(self, nombre: str, precio: float, stock: int) -> Producto:
        """
        Crea y registra un nuevo producto en el sistema.
        Lanza ValueError si falla alguna validación de atributos.
        """
        producto = Producto(nombre, precio, stock)
        self.dao.guardar(producto)
        return producto

    def vender(self, producto_id: int, cantidad: int) -> Producto:
        """
        Realiza la venta de un producto reduciendo su stock.
        Lanza:
          1. ValueError: Si la cantidad a vender es menor o igual a 0.
          2. ValueError: Si el producto con el ID especificado no existe.
          3. StockInsuficienteError: Si el stock actual es menor a la cantidad solicitada.
        """
        # Raise 1: Validación de cantidad
        if cantidad <= 0:
            raise ValueError("La cantidad a vender debe ser mayor a 0")

        # Buscar el producto
        producto = self.dao.buscar_por_id(producto_id)

        # Raise 2: Validación de existencia del producto
        if producto is None:
            raise ValueError(f"Producto con ID {producto_id} no encontrado.")

        # Raise 3: Validación de stock
        if producto.stock < cantidad:
            raise StockInsuficienteError(
                f"Stock insuficiente para vender {cantidad} unidades de '{producto.nombre}'. "
                f"Stock actual: {producto.stock}."
            )

        # Disminuir el stock (activa el setter de Producto)
        producto.stock -= cantidad

        # Guardar en base de datos
        self.dao.actualizar(producto)
        return producto

    def listar_productos(self) -> list:
        """
        Retorna la lista de todos los productos en el inventario.
        """
        return self.dao.buscar_todos()

    def obtener_producto(self, producto_id: int) -> Producto:
        """
        Obtiene un producto por su ID.
        """
        return self.dao.buscar_por_id(producto_id)
