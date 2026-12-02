# Requerimientos

Wiki académica de bases de datos NoSQL con MongoDB · Universidad Distrital Francisco José de Caldas

## Alcance

El anteproyecto del 21 de noviembre de 2026 plantea una wiki local para estudiantes del curso. El equipo puede gestionar fichas académicas y demostrar desde el navegador que los cambios se guardan en MongoDB y sobreviven al reinicio de Flask.

## Requerimientos funcionales y criterios de aceptación

| ID | Requerimiento | Criterio de aceptación | Estado |
| --- | --- | --- | --- |
| RF-01 | Consultar el catálogo y el detalle de una ficha | El catálogo muestra fichas de MongoDB. El detalle contiene resumen, secciones y fuentes. | Implementado |
| RF-02 | Buscar por parte del título y filtrar por categoría | La búsqueda y la categoría se pueden usar juntas. Cambiar a una categoría distinta excluye la ficha de prueba. | Implementado |
| RF-03 | Crear fichas desde un formulario | Una ficha válida aparece en el catálogo y queda registrada en la colección `articulos`. | Implementado |
| RF-04 | Editar una ficha | Los cambios se guardan en MongoDB y aparecen al volver a abrir la ficha. | Implementado |
| RF-05 | Eliminar una ficha con confirmación | La interfaz pide confirmación. Tras confirmar, la ficha desaparece del catálogo y de MongoDB. | Implementado |
| RF-06 | Registrar referencias bibliográficas | El formulario permite escribir una referencia por línea. Las URL completas en líneas independientes se abren como enlaces en el detalle. | Implementado |
| RF-07 | Incluir al menos cinco fichas de ejemplo | La carga de datos iniciales deja material suficiente para recorrer el catálogo. La instancia local contiene 30 fichas. | Implementado |
| RF-08 | Consultar publicaciones académicas con enlaces a PDF | La Biblioteca ofrece búsqueda y filtros por tema, año, tipo e idioma del PDF. | Implementado como ampliación |

## Requerimientos técnicos y de entrega

- Flask recibe solicitudes HTTP, valida formularios y accede a MongoDB mediante PyMongo.
- Las secciones y referencias se guardan como arreglos dentro de cada documento de `articulos`.
- Los cambios deben conservarse al reiniciar Flask. Docker Compose usa el volumen `mongo_data` para conservar los datos de MongoDB.
- El código fuente y las instrucciones de ejecución local se entregan en el repositorio. [Instrucciones de instalación](../README.md)

## Alcance de los archivos

El anteproyecto pide almacenar referencias. Un usuario puede añadir una URL a un archivo en una ficha. La Biblioteca carga sus publicaciones desde un catálogo del repositorio. La carga de archivos desde el computador y el alta de publicaciones de la Biblioteca desde la web quedan fuera del alcance acordado.
