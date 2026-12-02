# Wiki académica NoSQL

Aplicación web académica desarrollada con Flask y MongoDB para consultar y gestionar artículos sobre bases de datos NoSQL.

**Universidad Distrital Francisco José de Caldas** · Bases de Datos NoSQL

| Integrante | Código |
| --- | --- |
| Carol Stefanya Velasco Rodríguez | 20231020215 |
| Sergio Nicolas Mendivelso Martínez | 20231020227 |
| Elian Pardo Pardo Ariza | 202020118 |

## Contenido de la entrega

- Documentos de entrega en PDF
  - [Requerimientos](./Docs/requerimientos.pdf)
  - [Manual de usuario ilustrado](./Docs/manual-de-usuario.pdf)
  - [Funcionalidad](./Docs/funcionalidad.pdf)
  - [Diseño de bases de datos y software](./Docs/diseno-de-bases-de-datos-y-software.pdf)
- `app.py`, `templates/` y `static/` contienen el servidor y la interfaz.
- `scripts/` contiene los cargadores y los datos de la Biblioteca. `tests/` contiene las pruebas automatizadas.

## Requisitos

- Docker Desktop, o bien Python 3.11 y MongoDB local
- Git opcional

## Ejecutar con Docker

```powershell
docker compose up -d --build --wait
docker compose exec -T web python scripts/seed_from_wikipedia.py
```

Abre [la wiki local](http://localhost:5000/). El segundo comando carga las fichas de ejemplo y requiere acceso a Wikipedia. Ejecútalo una vez al preparar una base nueva. Si lo repites, actualiza las fichas de ejemplo por título.

Para cerrar los servicios y conservar la base de datos, ejecuta `docker compose down`.

## Ejecutar sin Docker

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts/seed_from_wikipedia.py
python scripts/seed_publicaciones.py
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
- Biblioteca académica en `/biblioteca` con búsqueda, filtros y enlaces a los PDF originales.

## Aplicación ejecutándose

Mientras Docker Desktop esté activo, la aplicación queda disponible en:

- Sitio web: `http://localhost:5000`
- API: `http://localhost:5000/api/articulos`

## Datos

Los 30 artículos iniciales pueden cargarse desde Wikipedia en español y documentación oficial abierta mediante `scripts/seed_from_wikipedia.py`. Cuando existe, cada artículo incluye un enlace a la documentación oficial del proyecto.

MongoDB guarda los metadatos de la biblioteca en la colección `publicaciones`. Docker carga el catálogo automáticamente al iniciar la aplicación. Los PDF se abren en los sitios de origen.
