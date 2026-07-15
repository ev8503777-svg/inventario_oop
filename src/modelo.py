class Producto:
    def __init__(self, nombre: str, precio: float, stock: int, id: int = None):
        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    @property
    def id(self):
        """Getter para el ID del producto."""
        return self._id

    @id.setter
    def id(self, value):
        """Setter para el ID del producto."""
        self._id = value

    @property
    def nombre(self):
        """Getter para el nombre del producto."""
        return self._nombre

    @nombre.setter
    def nombre(self, value):
        """Setter para el nombre del producto con validación."""
        if not value or not str(value).strip():
            raise ValueError("El nombre no puede estar vacío.")
        self._nombre = str(value).strip()

    @property
    def precio(self):
        """Getter para el precio del producto."""
        return self._precio

    @precio.setter
    def precio(self, value):
        """Setter para el precio del producto. Debe ser mayor a 0."""
        try:
            val = float(value)
        except (TypeError, ValueError):
            raise ValueError("El precio debe ser un número válido.")
        if val <= 0:
            raise ValueError("El precio debe ser mayor a 0")
        self._precio = val

    @property
    def stock(self):
        """Getter para el stock del producto."""
        return self._stock

    @stock.setter
    def stock(self, value):
        """Setter para el stock del producto. Debe ser mayor o igual a 0."""
        try:
            val = int(value)
        except (TypeError, ValueError):
            raise ValueError("El stock debe ser un número entero válido.")
        if val < 0:
            raise ValueError("El stock debe ser mayor o igual a 0")
        self._stock = val

    def __repr__(self):
        return f"Producto(id={self.id}, nombre='{self.nombre}', precio={self.precio}, stock={self.stock})"
