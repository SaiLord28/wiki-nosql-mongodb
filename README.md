# Wiki académica NoSQL

Aplicación web académica desarrollada con Flask y MongoDB para consultar y gestionar artículos sobre bases de datos NoSQL.

## Requisitos

- Docker Desktop, o bien Python 3.11 y MongoDB local
- Git opcional

## Ejecutar con Docker

```powershell
docker compose up -d --build
python -m pip install -r requirements.txt
python scripts/seed_from_wikipedia.py
```

Abre `http://localhost:5000`.

> Si ejecutas el cargador desde tu máquina local, usa MongoDB en `localhost:27017`. Si solo ejecutas el cargador dentro de Docker, configura `MONGO_URI=mongodb://mongo:27017`.

## Ejecutar sin Docker

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
python scripts/seed_from_wikipedia.py
python app.py
```

MongoDB debe estar disponible en `mongodb://localhost:27017`.

## Funcionalidades

- Catálogo de artículos
- Búsqueda por título/resumen
- Filtro por categoría
- Crear, editar y eliminar artículos
- Confirmación antes de eliminar
- Persistencia en MongoDB
- API JSON simple en `/api/articulos`

## Aplicación ejecutándose

Mientras Docker Desktop esté activo, la aplicación queda disponible en:

- Sitio web: `http://localhost:5000`
- API: `http://localhost:5000/api/articulos`

## Datos

Los 30 artículos iniciales pueden cargarse desde Wikipedia en español y documentación oficial abierta mediante `scripts/seed_from_wikipedia.py`. Cuando existe, cada artículo incluye un enlace a la documentación oficial del proyecto.
