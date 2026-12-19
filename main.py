
class Estudiante:
    # Constructor de la clase
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    # Metodo para mostrar los datos
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Carrera:", self.carrera)

    # Metodo para estudiar
    def estudiar(self):
        print(self.nombre, "esta estudiando.")


# Creacion de objetos
estudiante1 = Estudiante("Carlos", 20, "Ingenieria en Sistemas")
estudiante2 = Estudiante("Maria", 22, "Administracion")

# Utilizacion de los objetos
print("=== ESTUDIANTE 1 ===")
estudiante1.mostrar_informacion()
estudiante1.estudiar()

print("\n=== ESTUDIANTE 2 ===")
estudiante2.mostrar_informacion()
estudiante2.estudiar()
