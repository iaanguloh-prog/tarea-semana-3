Sistema de Gestión de Mascotas

Estudiante:   Isaac Angulo Holguin
Materia:      Programación Orientada a Objetos
Paralelo:     "K"
Semana:       3

Descripción de los programas desarrollados
Este repositorio contiene un pequeño sistema de gestión de mascotas desarrollado en Python utilizando dos enfoques diferentes para resolver el mismo 
problema (registrar y mostrar la información básica: nombre, especie y edad):

Programación Tradicional (`programacion_tradicional/tradicional.py`):Resuelve el problema usando variables, entrada de datos por teclado y funciones separadas (`registrar_mascota`
y `mostrar_informacion`), sin utilizar clases ni objetos.
Programación Orientada a Objetos (`programación POO/`):Divide la solución en dos archivos. En `mascota.py` se define la clase `Mascota` con sus atributos (`nombre`, `especie`, `edad`) 
y sus métodos (`mostrar_informacion` y `hacer_sonido`). En `main.py` se crean dos objetos a partir de esa clase y se ejecutan sus métodos para mostrar los resultados.

Reflexión: Programación Tradicional vs. Programación Orientada a Objetos
Al desarrollar ambos programas pude notar las siguientes diferencias:

En la Programación Tradicional, el código se enfoca en los pasos o funciones que se ejecutan y los datos se manejan por separado mediante variables. Es práctica para programas cortos y
 sencillos, como pedir y mostrar los datos de una sola mascota.
En la Programación Orientada a Objetos (POO), los datos (atributos) y las acciones (métodos) se agrupan dentro de una misma estructura llamada clase. Esto permite organizar mejor el código,
separar responsabilidades en distintos archivos y crear fácilmente varias mascotas (`mascota1` y `mascota2`) a partir del mismo molde sin repetir tanto código.
