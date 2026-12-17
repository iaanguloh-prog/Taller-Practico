class Producto:
    """Representa un plato, bebida o producto disponible en el restaurante."""

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float):
        # Inicializamos los atributos básicos del producto
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = True

    def cambiar_disponibilidad(self, estado: bool):
        """Permite marcar el producto como disponible (True) o agotado (False)."""
        self.disponible = estado

    def __str__(self) -> str:
        # Representación legible del objeto en texto
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f} | {estado}"