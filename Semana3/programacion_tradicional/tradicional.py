
def registrar_mascota():
    print("=== REGISTRO DE MASCOTA ===")

    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    print("\n=== INFORMACIÓN DE LA MASCOTA ===")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")


# Programa principal
nombre, especie, edad = registrar_mascota()
mostrar_informacion(nombre, especie, edad)
