# Programa 1: Gestión de mascotas con Programación Tradicional
# En este enfoque solo usamos funciones y variables, sin clases ni objetos.

def registrar_mascota():
    """Solicita los datos de la mascota por teclado y los retorna."""
    print(" ********** Registro de Mascota ********** ")
    nombre = input("Por favor ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie a la cual pertecece (ej. Perro, Gato, Ave): ")
    edad = int(input("Ingrese la edad en años: "))
    
    
    # Retornamos los tres datos juntos
    return nombre, especie, edad

def mostrar_informacion(nombre, especie, edad):
    """Recibe los datos de la mascota y los muestra de forma organizada."""
    print("\n ********** Información de la Mascota ********** ")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} años")
    print(" **************************************************** ")

def main():
    # Llamamos a la función para registrar y guardamos los datos en variables
    nombre, especie, edad = registrar_mascota()
    
    # Llamamos a la función para mostrar los datos registrados
    mostrar_informacion(nombre, especie, edad)

# Punto de entrada del programa
if __name__ == "__main__":
    main()