# Modelo de datos

## Decisión principal

Las fichas se guardan en la colección `articulos`. Las secciones y las referencias son arreglos embebidos dentro de cada artículo. La Biblioteca utiliza la colección `publicaciones`. [Diseño de bases de datos y software](./diseno-de-bases-de-datos-y-software.md)

Esta decisión permite recuperar el contenido completo de un artículo con una consulta y evita operaciones JOIN entre varias colecciones.

## Documento

```json
{
  "_id": "ObjectId",
  "titulo": "MongoDB",
  "categoria": "Documentales",
  "resumen": "Descripción breve.",
  "secciones": [
    {
      "titulo": "Concepto",
      "contenido": "Texto de la sección."
    }
  ],
  "referencias": [
    "Autor. Título. Fuente o URL."
  ],
  "fecha_creacion": "ISODate",
  "fecha_actualizacion": "ISODate"
}
```

## Reglas

- `titulo`, `categoria`, `resumen`, `secciones` y `referencias` son obligatorios en el formulario.
- `titulo` y `categoria` deben existir para ubicar y filtrar artículos.
- Las secciones se almacenan como arreglos de objetos para conservar su título y contenido.
- Las referencias se almacenan como arreglos de texto.
- Los identificadores MongoDB mantienen el funcionamiento independiente de bases SQL.

## Índices

El cargador crea índices ascendentes sobre `titulo` y `categoria`. El índice de categoría sirve para el filtro por coincidencia exacta. La búsqueda de texto parcial usa expresiones regulares.
