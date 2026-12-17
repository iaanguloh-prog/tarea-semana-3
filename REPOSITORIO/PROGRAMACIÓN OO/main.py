# Archivo principal para probar la clase Mascota
from mascota import Mascota

def main():
    # Creación de dos objetos (instancias) de la clase Mascota
    mascota1 = Mascota("Max", "Perro", 3)
    mascota2 = Mascota("Luna", "Gato", 2)

    # Ejecución de los métodos para el primer objeto
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    # Ejecución de los métodos para el segundo objeto
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()

if __name__ == "__main__":
    main()