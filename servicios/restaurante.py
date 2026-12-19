class Restaurante:
    """Administra los productos y clientes del restaurante."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Agregar un producto
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Agregar un cliente
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Mostrar los registros
    def mostrar_informacion(self):
        print(f"Restaurante: {self.nombre}")

        print("\nProductos:")
        for producto in self.productos:
            print(producto)

        print("\nClientes:")
        for cliente in self.clientes:
            print(cliente)
