# Importamos las clases desde sus respectivos módulos
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # 1. Creamos la instancia del servicio principal (Restaurante)
    mi_restaurante = Restaurante(" Alimentando a la UEA  ", "Km. 2½, vía Puyo  Tena (Paso Lateral)")

    # 2. Creamos objetos de tipo Producto
    plato1 = Producto("P01", "Maito de tilapia", "Plato Fuerte", 7.50)
    plato2 = Producto("P02", "Pinchos de Chontacuro", "Entrada", 3.50)
    bebida1 = Producto("B01", "Agua de Guayusa", "Bebida", 1.50)

    # Probamos un método propio del producto (ej. marcar uno como agotado)
    plato2.cambiar_disponibilidad(False)

    # 3. Creamos objetos de tipo Cliente
    cliente1 = Cliente("1205060575", "Isaac Angulo", "0995656562")
    cliente2 = Cliente("1205432675", "Jenniffer Santana", "0965858585")

    # Probamos un método propio del cliente
    cliente1.actualizar_telefono("0990009999")

    # 4. Agregamos los objetos al restaurante
    mi_restaurante.agregar_producto(plato1)
    mi_restaurante.agregar_producto(plato2)
    mi_restaurante.agregar_producto(bebida1)

    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    # 5. Mostramos la información organizada en consola
    mi_restaurante.mostrar_productos()
    mi_restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()