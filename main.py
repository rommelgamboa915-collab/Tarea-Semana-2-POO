# Importar las clases del proyecto
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Crear el restaurante
restaurante = Restaurante("El Buen Sabor")

# Crear productos
producto1 = Producto("Arroz con pollo", 5.50)
producto2 = Producto("Jugo natural", 2.00)

# Crear clientes
cliente1 = Cliente("Carlos", "0991234567")
cliente2 = Cliente("María", "0987654321")

# Agregar productos y clientes
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar información
restaurante.mostrar_informacion()
