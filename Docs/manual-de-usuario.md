# Manual de usuario

Wiki académica de bases de datos NoSQL con MongoDB · Universidad Distrital Francisco José de Caldas

## Abrir la wiki

Con Docker Desktop activo, abre una terminal en el repositorio y ejecuta `docker compose up -d --build`. Si es la primera vez y el Catálogo está vacío, ejecuta `docker compose exec -T web python scripts/seed_from_wikipedia.py`. La Biblioteca se carga al iniciar el servicio web. [Abrir la wiki local](http://localhost:5000/)

## Consultar una ficha

1. Selecciona **Catálogo**.
2. Escribe parte del título en **Buscar fichas** o elige una **Categoría**. Pulsa **Buscar**.
3. Selecciona **Leer ficha** para ver el resumen, las secciones, las publicaciones relacionadas disponibles y las referencias.

## Crear una ficha y añadir un enlace a un PDF

1. Pulsa **Nueva ficha** en la barra superior.
2. Completa el título, la categoría y un resumen de al menos 20 caracteres. El título requiere al menos tres caracteres.
3. En **Secciones**, escribe cada bloque como `Título: contenido` y deja una línea en blanco entre bloques.
4. En **Referencias**, pega la URL completa del PDF en su propia línea, empezando por `https://` o `http://`. Si agregas la cita bibliográfica, escríbela en otra línea.
5. Pulsa **Crear ficha**. Abre el enlace desde **Referencias** en el detalle.

El formulario guarda la dirección del archivo. Para compartir un PDF que solo está en tu computador, primero necesitas una URL accesible para las personas que van a consultarlo.

## Editar o eliminar

- Para editar, abre la ficha, pulsa **Editar**, modifica los campos y selecciona **Guardar cambios**.
- Para eliminar, abre la ficha, pulsa **Eliminar** y confirma con **Sí, eliminar**. Puedes cancelar desde el cuadro de confirmación.

## Encontrar publicaciones en español

Abre **Biblioteca** y selecciona **PDF en español** o usa el filtro **Idioma del PDF**. Puedes combinarlo con título, autor, tema, año o tipo. **Leer PDF** abre el documento y **Ver fuente** abre la página de la publicación. [Biblioteca en español](http://localhost:5000/biblioteca?idioma=Espa%C3%B1ol)
