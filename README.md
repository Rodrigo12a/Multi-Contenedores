# 🐳 Multi-Contenedores aplicado con docker por Rodrigo Osorio Rojas 8B
## UNIVERSIDAD POLITÉCNICA DEL ESTADO DE TLAXCALA
## Descripción del Proyecto

Este proyecto demuestra la implementación y gestión de múltiples contenedores utilizando Docker y Docker Compose.
Se desarrolló una arquitectura compuesta por:

- 🐍 Aplicación Python
- 🗄 Base de datos MySQL
- ⚡ Redis como herramienta adicional
- 🌐 Red personalizada Docker
- 💾 Persistencia de datos mediante volúmenes

El objetivo fue demostrar:

## Sesión 2:
- Despliegue de contenedor Python ejecutando scripts
- Integración de múltiples contenedores en una red Docker
- Comunicación entre servicios
- Persistencia de datos
- Orquestación con Docker Compose

---

## Arquitectura

Servicios implementados:

1. **mysql**
   - Base de datos relacional
   - Persistencia mediante volumen Docker

2. **redis**
   - Almacenamiento en memoria (key-value)

3. **python-app**
   - Script que:
     - Se conecta a MySQL
     - Crea tabla
     - Inserta datos
     - Se conecta a Redis
     - Guarda una clave

Todos los servicios están conectados mediante una red Docker personalizada tipo `bridge`.

---

## Estructura del Proyecto

multi-container-app/
│
├── docker-compose.yml
├── README.md
└── app/
    ├── Dockerfile
    ├── requirements.txt
    └── app.py


---

## Requisitos Previos

Para ejecutar el proyecto se requiere:

- Docker Desktop instalado
- Docker Compose habilitado
- Sistema Windows, Linux o MacOS

Verificar instalación:

docker --version
docker compose version


---

## Instrucciones para Ejecutar el Proyecto Localmente

### 1️ Clonar el repositorio

git clone https://github.com/Rodrigo12a/Multi-Contenedores.git
cd multi-container-app


---

### 2️ Construir y levantar los contenedores

docker compose up --build


Esto realizará:

- Descarga de imágenes
- Construcción de la imagen Python
- Creación de red Docker
- Creación de volumen
- Ejecución de contenedores

---

### 3️ Verificar contenedores activos

docker ps


Deben aparecer:

- mysql-container
- redis-container
- python-container

---

## Verificación de Comunicación

### Verificar red Docker

docker network ls
docker network inspect multi-container-app_app-network


---

### Probar conexión desde Python (internamente)

docker exec -it python-container bash
ping mysql
ping redis


Esto confirma que los contenedores están comunicándose mediante la red interna.

---

## 💾 Verificación de Persistencia de Datos

1️ Detener contenedores:

docker compose down


2️ Levantarlos nuevamente:

docker compose up


3️ Acceder a MySQL:

docker exec -it mysql-container mysql -u root -p


Contraseña: root


4️ Consultar datos:

```sql
USE prueba;
SELECT * FROM test;