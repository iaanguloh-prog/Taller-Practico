class Restaurante:
    """Administra el listado de productos y los clientes registrados."""

    def __init__(self, nombre: str, direccion: str):
        self.nombre = nombre
        self.direccion = direccion
        # Listas para almacenar los objetos creados
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Agrega un objeto Producto al menú del restaurante."""
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        """Agrega un objeto Cliente a la lista de clientes."""
        self.clientes.append(cliente)

    def mostrar_productos(self):
        """Muestra de forma organizada todos los productos del menú."""
        print(f"\n ********** MENÚ DE {self.nombre.upper()} ********** ")
        if not self.productos:
            print("No hay productos registrados.")
            return
        for producto in self.productos:
            print(producto)  # Llama automáticamente al método __str__() de Producto

    def mostrar_clientes(self):
        """Muestra de forma organizada todos los clientes registrados."""
        print(f"\n ********** CLIENTES REGISTRADOS EN {self.nombre.upper()} ********** ")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes:
            print(cliente)  # Llama automáticamente al método __str__() de Cliente