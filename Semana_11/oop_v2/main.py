from .animal import Animal

animales = []

siguiente_id = 1

def registrar_animal():
    global siguiente_id

    nombre = input("¿Cuál es el nombre? ")
    edad = pedir_entero("¿Cuántos años tiene? ", 0)
    especie = input("¿Cuál es la especie? ")
    ciudad = input("¿En qué ciudad está? ")
    peso = pedir_decimal("¿Cuál es su peso? ", 0)

    texto_vacunas = input("Ingrese las vacunas separadas por comas: ")
    if texto_vacunas.strip() == "":
        vacunas = []
    else:
        vacunas_limpias = []
        vacunas = texto_vacunas.split(",")

        for vacuna in vacunas:
            vacuna = vacuna.strip()
            if vacuna != "" and vacuna not in vacunas_limpias:
                vacunas_limpias.append(vacuna)

        vacunas = vacunas_limpias

    animal = Animal(siguiente_id, nombre, edad, especie, ciudad, peso, vacunas)
    animales.append(animal)
    siguiente_id += 1
    print("Animal registrado correctamente. ID:", animal.id)

def mostrar_animales():
    if not animales:
        print("No hay animales registrados.")
        return

    for animal in animales:
        print(animal.resumen())

def buscar_animal(id_buscar):
        
        encontrado = False

        for animal in animales:
            if animal.id == id_buscar:
                print(animal.resumen())
                encontrado = True
                break

        if not encontrado:
            print("Animal no encontrado.")

def modificar_animal(id_modificar):
    encontrado = False

    for animal in animales:
        if animal.id == id_modificar:
            nuevo_nombre = input("Ingrese el nuevo nombre: ")
            animal.nombre = nuevo_nombre
            encontrado = True
            print("Animal modificado correctamente.")
            break

    if not encontrado:
        print("Animal no encontrado.")

def eliminar_animal(id_eliminar):
    encontrado = False

    for animal in animales:
            if animal.id == id_eliminar:
                animales.remove(animal)
                encontrado = True
                print("Animal eliminado correctamente.")
                break

    if not encontrado:
        print("Animal no encontrado.")

def pedir_entero(mensaje, minimo):
    while True:
        try:
            numero = int(input(mensaje))
            
            if numero < minimo:
                print("El valor no puede ser menor que", minimo)
                continue
            return numero
        except ValueError:
            print("Debe ingresar un número entero.")

def pedir_decimal(mensaje, minimo):
    while True:
        try:
            numero = float(input(mensaje))

            if numero < minimo:
                print("El valor no puede ser menor que", minimo)
                continue
            return numero
        except ValueError:
            print("Debe ingresar un número decimal.")

while True:
    print("1. Registrar animal")
    print("2. Ver animales")
    print("3. Buscar animal")
    print("4. Modificar animal")
    print("5. Eliminar animal")
    print("6. Salir")

    opcion = pedir_entero("Seleccione una opción: ", 1)

    if opcion == 1:
        registrar_animal()
    elif opcion == 2:
        mostrar_animales()
    elif opcion == 3:
        id_buscar = pedir_entero("Ingrese el ID del animal: ", 1)
        buscar_animal(id_buscar) 
    elif opcion == 4:
        id_modificar = pedir_entero("Ingrese el ID del animal:", 1)
        modificar_animal(id_modificar)
    elif opcion == 5:
        id_eliminar = pedir_entero("Ingrese el ID del animal:", 1)
        eliminar_animal(id_eliminar)
    elif opcion == 6:
        print("Saliendo del programa...")
        break

    else:
        print("Opción no válida.")
        