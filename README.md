# Inventario OOP - Equipo Josué, Mateo & Berenice

Este es un sistema de gestión de inventario orientado a objetos con SQLite.

## Roles del Equipo
- **Líder/Arquitecto (Administrador)**: Emmanuel (Coordinación de Git, UML, `main.py`, `db.py`, `.env`)
- **Backend DAO**: Mateo (`dao.py`, `modelo.py`, encapsulación y `@property`)
- **Lógica de Negocio**: Josué (`servicio.py`, excepciones custom `StockInsuficienteError`)
- **QA/Pruebas**: Berenice (`tests/test_producto.py` y `requirements.txt`)

## Diagrama de Clases (UML)
```mermaid
classDiagram
    direction LR
    class Producto {
        -int _id
        -str _nombre
        -float _precio
        -int _stock
        +id : int
        +nombre : str
        +precio : float
        +stock : int
        +__init__(nombre, precio, stock, id)
        +__repr__()
    }

    class ProductoDAO {
        +guardar(producto: Producto) int
        +buscar_por_id(producto_id: int) Producto
        +buscar_todos() List~Producto~
        +actualizar(producto: Producto) void
    }

    class InventarioService {
        -ProductoDAO dao
        +__init__(dao: ProductoDAO)
        +registrar_producto(nombre: str, precio: float, stock: int) Producto
        +vender(producto_id: int, cantidad: int) Producto
        +listar_productos() List~Producto~
        +obtener_producto(producto_id: int) Producto
    }

    class StockInsuficienteError {
        +__init__(mensaje: str)
    }

    class Exception {
        <<global>>
    }

    StockInsuficienteError --|> Exception : Herencia (Hereda de)
    InventarioService o-- ProductoDAO : Dependencia / Inyección (Agregación)
    InventarioService ..> Producto : Usa / Retorna
    ProductoDAO ..> Producto : Persiste / Mapea
```

## Estructura del Proyecto
- `src/`: Contiene el código fuente (`modelo.py`, `dao.py`, `servicio.py`, `db.py`).
- `tests/`: Contiene las pruebas unitarias (`test_producto.py`).
- `main.py`: Menú e interactividad principal del sistema.

## Requisitos de Ejecución
1. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
2. Ejecutar la aplicación:
   ```bash
   python main.py
   ```
3. Ejecutar pruebas unitarias:
   ```bash
   python -m unittest discover -s tests
   ```
