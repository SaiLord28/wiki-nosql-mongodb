# Diseño de bases de datos y software

Wiki académica de bases de datos NoSQL con MongoDB · Universidad Distrital Francisco José de Caldas

## Arquitectura

```mermaid
flowchart LR
    A["Navegador"] <-->|HTTP| B["Flask y plantillas Jinja"]
    B <-->|PyMongo| C[("MongoDB 7")]
    C --- D["Volumen mongo_data"]
    A --> E["PDF en el sitio de origen"]
```

Flask valida solicitudes, ejecuta consultas con PyMongo y renderiza HTML mediante Jinja. Docker Compose ejecuta los servicios `web` y `mongo`. MongoDB persiste los documentos en un volumen nombrado. Los enlaces a PDF se abren directamente en el sitio de origen.

## Modelo documental

Base de datos predeterminada: `wiki_nosql`.

| Colección | Campos clave | Uso |
| --- | --- | --- |
| `articulos` | `_id` (ObjectId), `titulo`, `categoria`, `resumen`, `secciones`, `referencias`, `fecha_creacion`, `fecha_actualizacion` | Fichas editables. `secciones` contiene objetos con título y contenido. `referencias` contiene cadenas. Las fechas se almacenan como fechas BSON en UTC. |
| `publicaciones` | `_id` (cadena estable), `titulo`, `autores`, `anio`, `tipo`, `fuente`, `fuente_url`, `pdf_url`, `resumen`, `temas`, `idioma` | Metadatos de publicaciones externas. `autores` y `temas` son arreglos. `anio` es entero. |

Las secciones y las referencias se embeben para recuperar toda la ficha en una consulta. La relación con publicaciones es por el título exacto de la ficha presente en `publicaciones.temas`. Si se renombra una ficha, hay que actualizar ese tema en el catálogo de publicaciones para mantener el vínculo. Los cargadores crean índices sobre `articulos.titulo`, `articulos.categoria` y `publicaciones.temas`. La búsqueda por texto usa expresiones regulares.

## Rutas principales

| Ruta | Método | Función |
| --- | --- | --- |
| `/` | GET | Catálogo, búsqueda y filtro por categoría. |
| `/articulos/nuevo` | GET, POST | Mostrar formulario y crear ficha. |
| `/articulos/<id>` | GET | Mostrar ficha, referencias y publicaciones relacionadas. |
| `/articulos/<id>/editar` | GET, POST | Mostrar formulario y guardar cambios. |
| `/articulos/<id>/eliminar` | POST | Eliminar la ficha. La confirmación ocurre en la interfaz. |
| `/biblioteca` | GET | Consultar publicaciones con búsqueda y filtros. |
| `/api/articulos` | GET | Listar fichas en JSON sin secciones ni referencias. |

## Carga de datos y alcance operativo

`scripts/seed_from_wikipedia.py` agrega o actualiza fichas de ejemplo por título. `scripts/seed_publicaciones.py` agrega o reemplaza los registros del catálogo de publicaciones por identificador estable. Docker ejecuta el segundo cargador al iniciar el servicio web.

La aplicación está pensada para la demostración local del curso. El acceso a edición es común al grupo y la aplicación carece de cuentas y roles. MongoDB conserva las referencias y los metadatos de publicaciones. Los archivos PDF permanecen en sus sitios de origen.
