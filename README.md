Sistema Básico de Gestión de Restaurante

Estudiante: Isaac Angulo Holguin
Asignatura: POO
Paralelo  :  "E"

Descripción del sistema
El presente proyecto consiste en el desarrollo de un sistema básico de gestión para un restaurante utilizando el lenguaje de programación Python bajo el paradigma de la Programación 
Orientada a Objetos (POO). El sistema permite registrar productos (platos y bebidas) y clientes, gestionar estados básicos como la disponibilidad de un plato o la actualización 
de datos de contacto, y visualizar toda la información registrada de manera organizada en la consola. El objetivo principal es demostrar el uso correcto de clases, constructores,
métodos, importaciones y la comunicación entre distintos módulos.

Explicación de la estructura del proyecto
El proyecto está organizado en carpetas y archivos con responsabilidades específicas:

Carpeta restaurante_app: Es la carpeta principal que contiene todo el código fuente del sistema.

Carpeta modelos: Contiene las clases que representan los datos principales del negocio.

producto.py: Define la clase Producto con sus atributos (código, nombre, categoría, precio y disponibilidad) y sus métodos para gestionar y mostrar la información del plato o bebida.

cliente.py: Define la clase Cliente con sus atributos (cédula, nombre y teléfono) y sus métodos para actualizar datos y representar al cliente como texto.

Carpeta servicios: Contiene la lógica encargada de administrar los objetos del sistema.

restaurante.py: Define la clase Restaurante, la cual almacena las listas de productos y clientes, permitiendo agregar nuevos registros y mostrarlos ordenadamente en pantalla.

Archivo main.py: Es el punto de arranque del programa. Se encarga de importar las clases necesarias, crear los objetos de prueba, agregarlos al servicio principal y ejecutar la demostración
en consola.

Reflexión sobre la importancia de modularizar el software y separar responsabilidades
Modularizar el software y separar responsabilidades es fundamental para crear programas ordenados, fáciles de leer y sencillos de mantener. Al dividir un sistema en distintos archivos y 
carpetas según su función (modelos para los datos, servicios para la lógica y un archivo principal para la ejecución), se evita tener todo el código amontonado en un solo lugar. Esto 
facilita enormemente la detección de errores y permite realizar cambios o agregar nuevas funcionalidades en una parte específica del proyecto sin afectar el funcionamiento del resto del 
sistema.
