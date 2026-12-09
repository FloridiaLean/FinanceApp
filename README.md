# 📊 Gestor de Finanzas Personales

Aplicación personal desarrollada en Python para registrar y administrar ingresos, gastos, transferencias y conversiones entre pesos argentinos y dólares mediante diferentes tipos de cuentas ya sean orientadas a ahorros o gastos regulares.

Este proyecto nace de una necesidad real: reemplazar un sistema de seguimiento financiero realizado inicialmente en Excel para migrar a una aplicación más escalable, organizada y adaptable a las necesidades del usuario.

---

## 📚 Pilares de Aprendizaje y Buenas Prácticas

El foco del proyecto no es únicamente el resultado final, sino también el aprendizaje continuo de conceptos técnicos como:

- Programación Orientada a Funciones y Objetos: Modelado limpio del dominio financiero.
- Modularización y Arquitectura Escalable: Diseño pensado desde el día uno para migrar de consola a Flask sin romper el núcleo del negocio.
- Separación de Responsabilidades (SoC): Desacoplamiento total entre la lógica financiera, el almacenamiento de datos (SQL) y la interfaz de usuario.
- Persistencia y Modelado de Datos: Transición de estructuras en memoria hacia una base de datos relacional robusta.
- Desarrollo web con Flask: construcción de una interfaz web conectada con la lógica del backend.
- Control de Versiones Profesional: Uso estratégico de Git con flujo de trabajo basado en ramas (Feature Branch Workflow).

---

## 🎯 Objetivo

Desarrollar una plataforma web para la gestión de finanzas personales que permita registrar movimientos financieros y generar información útil a partir de ellas.

La aplicación busca ofrecer una visión completa de los movimientos y del dinero disponible, diferenciando los gastos e ingresos de las transferencias y conversiones entre activos propios.

El sistema permitirá administrar cuentas en distintas monedas, organizar operaciones mediante categorías y consultar información financiera a través de indicadores y estadísticas.

### Dinero disponible

Ejemplos de cuentas:
- Mercado Pago
- Efectivo
- Otras cuentas en pesos

Estas cuentas podrán utilizarse para registrar gastos, ingresos y transferencias.

### Ahorro

Inicialmente, el ahorro estará representado por dólares estadounidenses.

El sistema permitirá:
- Comprar dólares utilizando dinero disponible en pesos.
- Vender dólares para obtener dinero disponible en pesos.
- Registrar el precio de compra o venta.
- Calcular el valor estimado del ahorro en pesos argentinos.

Las conversiones entre pesos y dólares no serán consideradas ingresos ni gastos, ya que representan una transformación entre activos propios.

---
## 🧠 Funcionalidades

### Implementadas

- Creación de cuentas en ARS y USD.
- Consulta y listado de cuentas registradas.
- Edición del nombre de las cuentas.
- Validación de datos al crear y editar cuentas.
- Desactivación lógica de cuentas.
- Confirmación antes de desactivar una cuenta.
- Persistencia de información mediante SQLite.

### Planificadas

- Registro de ingresos.
- Registro de gastos.
- Transferencias entre cuentas.
- Compra de dólares.
- Venta de dólares.
- Validación de saldo disponible.
- Gestión de categorías.
- Historial de operaciones.
- Filtros por período, categoría y tipo de operación.
- Dashboard financiero.
- Estadísticas mensuales y anuales.
- Visualización de gastos por categoría.
- Ajustes de saldo para registrar rendimientos, comisiones y movimientos omitidos.

### Tipos de Operaciones

El sistema deberá soportar inicialmente los siguientes tipos de operaciones:

| Operación         | Origen        | Destino       | ¿Representa un gasto? |
| ----------------- | ------------- | ------------- | --------------------- |
| Ingreso           | Externo       | Cuenta        | No                    |
| Gasto             | Cuenta        | Externo       | Sí                    |
| Transferencia     | Cuenta        | Cuenta        | No                    |
| Compra de dólares | Cuenta en ARS | Ahorro en USD | No                    |
| Venta de dólares  | Ahorro en USD | Cuenta en ARS | No                    |


### Ejemplo de cuentas

| Nombre       | Moneda |  Saldo |
| ------------ | ------ |   $    |
| Mercado Pago | ARS    |   $    |
| Efectivo     | ARS    |   $    |
| Ahorro       | USD    |   $    |
 
---

## 🏗️ Arquitectura del Proyecto

La aplicación utiliza Python como lenguaje principal, Flask para gestionar la aplicación web y SQLite para almacenar la información.

Se busca mantener una arquitectura modular que permita ampliar las funcionalidades sin concentrar toda la lógica en un único archivo.


### Estructura actual

```
Finanzas - Personales/
│
├── models/
│   └── cuenta.py
│
├── routes/
│   ├── __init__.py
│   ├── inicio_routes.py
│   └── cuenta_routes.py
│
├── services/
│   └── cuenta_service.py
│
├── utils/
│   └── validaciones.py
│
├── static/
│   └── css/
│       └── style.css
│
├── templates/
│   ├── base.html
│   ├── inicio.html
│   ├── cuentas/
│   │   └── index.html
│   ├── operaciones/
│   │   └── index.html
│   └── categorias/
│       └── index.html
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
└── .gitignore
```

### Responsabilidades principales

models: representa las entidades del sistema.

routes: gestiona las solicitudes HTTP y conecta la interfaz con los servicios.

services: contiene la lógica de negocio y las operaciones sobre la base de datos.

utils: reúne funciones reutilizables, como las validaciones.

templates: contiene las vistas HTML renderizadas mediante Jinja2.

static: almacena los recursos estáticos, como CSS.

database.py: administra la conexión y la creación de las tablas de la base de datos.

app.py: inicializa Flask y registra los Blueprints.


---

## 🚀 Tecnologías 

Actualmente se planea utilizar:

- Python
- SQLite
- SQL
- Flask
- Jinja2
- HTML
- JavaScript
- CSS
- Git
- GitHub      

Las tecnologías y herramientas podrán evolucionar a medida que avance el proyecto.

---

## 🧩 Convención de Commits

El proyecto utilizará los siguientes tipos de commits:

- feat: nueva funcionalidad o mejora visible.
- fix: corrección de un error.
- refactor: reorganización del código sin modificar su comportamiento.
- docs: documentación.
- test: incorporación o modificación de pruebas.
- chore: tareas de mantenimiento, configuración o estructura del proyecto.

---

## 🚀 Estado del Proyecto

🚧 En desarrollo

Actualmente el proyecto se encuentra implementada la estructura inicial de la aplicación web, la conexión con SQLite y el módulo de gestión de cuentas.

El siguiente objetivo es desarrollar el módulo de operaciones, incorporando la lógica necesaria para registrar ingresos, gastos, transferencias y conversiones entre monedas.

El proyecto evolucionará progresivamente hacia una plataforma integral de gestión financiera personal.

---

## 👨‍💻 Autor

Leandro Floridia

Proyecto personal desarrollado como parte de mi proceso de aprendizaje en:

- Programación en Python
- Arquitectura de Software
- Desarrollo web
- Ciencia de datos aplicada a finanzas
- Git y GitHub

El objetivo del proyecto es evolucionar progresivamente desde una aplicación de consola hasta una aplicación web completa, aplicando buenas prácticas de programación y diseño de software durante todo el proceso.

---
