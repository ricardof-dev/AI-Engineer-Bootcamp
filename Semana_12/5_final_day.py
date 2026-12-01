
from Semana_11.oop_v2.animal import Animal

luna = Animal(
    1,
    "Luna",
    3,
    "Perro",
    "Cali",
    12.55,
    ["rabia", "moquillo"]
)

print(luna.resumen())

print(luna.agregar_vacuna("rabia"))

print(luna.agregar_vacuna("parvovirus"))

print(luna.vacunas)

max = Animal(
    2,
    "Max",
    5,
    "Perro",
    "Bogotá",
    20.5
)
print(max.resumen())
print(max.vacunas)
print(max.vacunado)

print(max.agregar_vacuna("rabia"))
print(max.vacunas)
print(max.vacunado)






'''

animal.py  →  ¿Cómo funciona?
main.py    →  ¿Qué hace el programa?
README.md  →  ¿Cómo lo entiendo y lo ejecuto?

ejecutamos proyecto para q se pueda subir

🧱 Nuestro modelo ya empieza a tomar forma
Animal
│
├── id        → identificador único
├── nombre    → str
├── edad      → int
├── peso      → float
└── vacunas   → list

Y fíjate en algo importante: el ID también nos va a facilitar las operaciones del menú:
1. Registrar
2. Ver
3. Buscar por ID
4. Modificar por ID
5. Eliminar por ID
6. Salir

------


Sin embargo, para agregar elementos a esa lista no necesitamos global, porque no estamos reemplazando la variable; estamos modificando el objeto lista:
animales.append(animal)


Esta diferencia es importante:
siguiente_id += 1
       ↑
reasignamos la variable → global necesario

animales.append(animal)
       ↑
modificamos la lista → global NO necesario

------

La diferencia es importante:
- break → rompe el ciclo y continúa después del while.
- exit() → termina todo el programa.
continue → salta a la siguiente iteración.



'''