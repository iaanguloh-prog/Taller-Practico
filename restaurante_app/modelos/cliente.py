class Cliente:
    """Representa a un cliente registrado en el restaurante."""

    def __init__(self, cedula: str, nombre: str, telefono: str):
        # Inicializamos los datos del cliente
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono

    def actualizar_telefono(self, nuevo_telefono: str):
        """Actualiza el número de contacto del cliente."""
        self.telefono = nuevo_telefono

    def __str__(self) -> str:
        # Representación legible del cliente en texto
        return f"Cliente: {self.nombre} | Cédula: {self.cedula} | Tel: {self.telefono}"