# Arquitectura y decisiones técnicas

## Tecnologías

- Flask como servidor web y API HTTP.
- PyMongo como cliente de MongoDB.
- MongoDB 7 como persistencia principal.
- HTML, CSS y JavaScript sin framework para mantener el prototipo simple.
- Docker Compose para ejecutar la aplicación y la base de datos de forma reproducible.

## Flujo

El navegador solicita las páginas al servidor Flask. Flask valida los formularios, construye las operaciones CRUD y consulta la colección `articulos`. MongoDB devuelve documentos BSON que se presentan como páginas HTML o como JSON.

## CRUD

- Crear: inserta un nuevo documento.
- Consultar: busca por título/resumen y filtra por categoría.
- Actualizar: reemplaza únicamente los campos editables.
- Eliminar: borra por `_id` después de confirmación en el navegador.

## Datos iniciales

Se usa el API público de Wikipedia en español para cargar 30 temas iniciales y documentación oficial abierta para tecnologías concretas. El contenido permite presentar datos reales sin escribir manualmente el material académico. Cada referencia conserva el enlace a la fuente.

## Persistencia

Docker usa un volumen nombrado `mongo_data`. Reiniciar el contenedor no elimina los datos almacenados. Sin Docker, se recomienda una instancia local de MongoDB con la variable `MONGO_URI`.
