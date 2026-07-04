## Autor

Nombre del estudiante: Rosaura Carla Wisum Sharup

Universidad Estatal Amazónica

Carrera: Tecnologías de la información 

Materia: Programación Orientada a Objetos

# Restaurante App

## Descripción

Restaurante App es un proyecto desarrollado en Python para demostrar los conceptos de Programación Orientada a Objetos (POO), utilizando herencia, encapsulación, polimorfismo y organización modular.

El sistema permite administrar productos de un restaurante mediante una clase padre llamada *Producto* y dos clases hijas: *Platillo* y *Bebida. Además, cuenta con una clase **Restaurante* encargada de almacenar y mostrar la información de los productos registrados.

---

## Objetivos

- Aplicar Programación Orientada a Objetos.
- Implementar herencia entre clases.
- Utilizar encapsulación para proteger atributos.
- Aplicar polimorfismo mediante la sobrescritura de métodos.
- Organizar el proyecto en módulos.

---

## Estructura del proyecto


restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── platillo.py
│   └── bebida.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
└── main.py


---

## Clases del proyecto

### Producto

Clase padre que contiene:

- nombre
- precio
- disponibilidad

Incluye métodos para:

- obtener_precio()
- cambiar_precio()
- mostrar_informacion()

---

### Platillo

Hereda de Producto.

Agrega un atributo propio, por ejemplo:

- calorías
- tipo de platillo
- tiempo de preparación

Sobrescribe el método:

- mostrar_informacion()

---

### Bebida

Hereda de Producto.

Agrega un atributo propio, por ejemplo:

- volumen
- tipo de bebida

Sobrescribe el método:

- mostrar_informacion()

---

### Restaurante

Clase encargada de:

- almacenar productos en una lista
- agregar productos
- mostrar todos los productos registrados

---

## Conceptos de POO aplicados

- Herencia
- Encapsulación
- Polimorfismo
- Constructores (_init_)
- Uso de super()
- Organización modular

---

## Ejecución

1. Abrir la terminal.
2. Ubicarse en la carpeta del proyecto.
3. Ejecutar:

bash
python main.py


---

## Requisitos cumplidos

- ✔️ Proyecto organizado en módulos.
- ✔️ Clase padre Producto.
- ✔️ Clases hijas Platillo y Bebida.
- ✔️ Uso de herencia.
- ✔️ Uso de super().
- ✔️ Encapsulación del atributo precio.
- ✔️ Métodos getter y setter.
- ✔️ Validación del precio.
- ✔️ Sobrescritura de métodos.
- ✔️ Polimorfismo.
- ✔️ Clase Restaurante.
- ✔️ Registro de varios productos.
- ✔️ Presentación de la información en consola.

---

