# Sistema de Gestión de Animales

Sistema de gestión de animales desarrollado en Python utilizando programación orientada a objetos (OOP).

## Funcionalidades

- Registrar animales.
- Ver animales registrados.
- Buscar un animal por ID.
- Modificar un animal.
- Eliminar un animal.
- Gestionar vacunas.
- Validar datos de entrada.
- Generar IDs automáticamente.

## Estructura del proyecto

```text
oop_v2/
├── animal.py
├── main.py
└── README.md
```

- `animal.py` → contiene el modelo `Animal` y la lógica relacionada con los animales.
- `main.py` → contiene el menú y la gestión del sistema.
- `README.md` → contiene la documentación del proyecto.

## Ejecución

El proyecto debe ejecutarse desde la carpeta raíz del repositorio utilizando Python como módulo:

```bash
py -3 -m Semana_11.oop_v2.main
```

### ¿Por qué se utiliza `-m`?

El archivo `main.py` utiliza una importación relativa:

```python
from .animal import Animal
```

Por esta razón, `main.py` se ejecuta como parte del paquete `Semana_11.oop_v2` y no directamente como un archivo independiente.

El comando:

```bash
py -3 -m Semana_11.oop_v2.main
```

le indica a Python que ejecute `main.py` como un módulo dentro de la estructura del proyecto, permitiendo que la importación de `Animal` funcione correctamente.

## Conceptos de OOP aplicados

- **Clases y objetos** → creación y utilización de la clase `Animal`.
- **Encapsulamiento** → la lógica y los datos relacionados con un animal se mantienen dentro de la clase.
- **Propiedades (`@property`)** → cálculo de `vacunado` a partir de la lista de vacunas.
- **Métodos** → comportamiento de los objetos, como `agregar_vacuna()` y `puede_adoptarse()`.
- **Validaciones mediante `@property.setter`** → control de los valores asignados a los atributos.
- **Composición mediante listas de objetos** → `main.py` administra una lista de objetos `Animal`.
- **Separación de responsabilidades entre módulos** → `animal.py` contiene el modelo y `main.py` gestiona la aplicación.

## Propósito y aprendizaje

Este proyecto forma parte del proceso de aprendizaje de Python y programación orientada a objetos.

El objetivo es aplicar conceptos fundamentales de desarrollo de software mediante la construcción de un sistema funcional, organizado en diferentes módulos y con validaciones de datos.

La experiencia adquirida en este proyecto sirve como base para continuar desarrollando habilidades de programación y avanzar posteriormente hacia proyectos de **Data Engineering y AI Engineering**, incorporando progresivamente manejo de archivos, bases de datos, ETL y otras tecnologías del roadmap.