
# Importar las clases del proyecto
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Crear el restaurante
restaurante = Restaurante("El Buen Sabor")

# Crear productos
producto1 = Producto("Arroz con pollo", "Plato", 5.50)
producto2 = Producto("Jugo natural", "Bebida", 2.00)

# Crear clientes
cliente1 = Cliente("Carlos", "0991234567")
cliente2 = Cliente("Maria", "0987654321")

# Agregar productos al restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

# Agregar clientes al restaurante
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar la información registrada
restaurante.mostrar_informacion()

