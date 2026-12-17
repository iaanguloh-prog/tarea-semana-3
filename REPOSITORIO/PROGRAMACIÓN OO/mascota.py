# Programa 2: Definición de la clase Mascota (POO)

class Mascota:
    # Método constructor: inicializa los atributos del objeto
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método para mostrar la información de la mascota
    def mostrar_informacion(self):
        print("\n ********** Información de la Mascota ********** ")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} años")

    # Método para simular el sonido según la especie
    def hacer_sonido(self):
        especie_lower = self.especie.lower() # Convertimmos la especie a minúscula  
        if especie_lower == "Perro": 
            print(f"{self.nombre} dice: ¡Guau, guau!")
        elif especie_lower == "Gato":
            print(f"{self.nombre} dice: ¡Miau!")
        else:
            print(f"{self.nombre} hace un sonido.")