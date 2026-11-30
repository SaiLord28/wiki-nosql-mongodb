# Modelo de datos

## Decisión principal

Se utiliza una sola colección de MongoDB llamada `articulos`. Las secciones y las referencias son arreglos embebidos dentro de cada artículo.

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

Se crean índices ascendentes sobre `titulo` y `categoria`. Mejoran las búsquedas por nombre y el filtro por categoría.
