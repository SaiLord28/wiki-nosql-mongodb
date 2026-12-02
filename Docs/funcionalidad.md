# Funcionalidad

Wiki académica de bases de datos NoSQL con MongoDB · Universidad Distrital Francisco José de Caldas

## Catálogo

El Catálogo reúne fichas breves que se pueden crear, consultar, actualizar y eliminar. La búsqueda compara el texto introducido con el título y el resumen. El filtro por categoría acota los resultados. El detalle presenta el contenido y convierte las referencias que consisten en una URL HTTP o HTTPS en enlaces clicables.

## Biblioteca académica

La Biblioteca reúne 30 publicaciones en la instancia local. Veinte tienen el PDF en español y diez en inglés. Cada registro muestra título, autores, año, tipo, idioma, resumen y enlaces a la fuente y al PDF. Las fichas muestran publicaciones relacionadas cuando el título de la ficha coincide con un tema de la publicación.

Un enlace añadido desde el formulario de una ficha aparece en las referencias de esa ficha. Para incorporar una publicación al catálogo de la Biblioteca, se actualiza `scripts/publicaciones.json` y se ejecuta el cargador. [Diseño de bases de datos y software](./diseno-de-bases-de-datos-y-software.md)

## Recorrido de demostración

| Paso | Acción | Evidencia esperada |
| --- | --- | --- |
| 1 | Crear una ficha de prueba con una URL de PDF en Referencias. | El enlace aparece en el detalle y la URL figura en el arreglo `referencias` en MongoDB. |
| 2 | Buscar la ficha por título y seleccionar su categoría. | La ficha aparece con la categoría correcta y queda excluida al cambiar de categoría. |
| 3 | Editar su título y guardar. | MongoDB muestra el título actualizado. |
| 4 | Ejecutar `docker compose restart web` y abrir el detalle otra vez. | La ficha editada y el enlace siguen disponibles. |
| 5 | Pulsar **Eliminar** y confirmar. | La ficha deja de aparecer en el Catálogo y en la colección. |

Para observar el documento desde la terminal, ejecuta `docker compose exec mongo mongosh wiki_nosql` y consulta `db.articulos.findOne({ titulo: "Título de prueba" })`. Repite la consulta con el título editado después de reiniciar y después de eliminar.
