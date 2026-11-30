"""Carga cinco artículos académicos usando contenido abierto de Wikipedia."""

import os
import sys
from datetime import datetime, timezone

import requests
from pymongo import ASCENDING, MongoClient


ARTICLES = [
    ("MongoDB", "Documentales"),
    ("Base de datos documental", "Documentales"),
    ("Serie temporal", "Series temporales"),
    ("Base de datos orientada a grafos", "Grafos"),
    ("Base de datos clave-valor", "Clave-valor"),
]


def get_summary(title):
    url = "https://es.wikipedia.org/w/api.php"
    headers = {
        "User-Agent": "WikiNoSQLAcademicProject/1.0 (educational use)"
    }
    response = requests.get(
        url,
        params={
            "action": "query",
            "prop": "extracts|info",
            "exintro": 1,
            "explaintext": 1,
            "inprop": "url",
            "titles": title,
            "format": "json",
            "formatversion": 2,
        },
        headers=headers,
        timeout=20,
    )
    response.raise_for_status()
    data = response.json()
    page = data["query"]["pages"][0]
    if "extract" not in page or "missing" in page:
        raise requests.RequestException(f"No se encontró la página '{title}'")
    return page["extract"][:900], page["fullurl"]


def main():
    uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    database_name = os.getenv("MONGO_DB", "wiki_nosql")
    client = MongoClient(uri, serverSelectionTimeoutMS=5000)
    client.admin.command("ping")
    collection = client[database_name].articulos

    collection.create_index([("titulo", ASCENDING)])
    collection.create_index([("categoria", ASCENDING)])
    now = datetime.now(timezone.utc)

    imported = 0
    for title, category in ARTICLES:
        try:
            summary, source_url = get_summary(title)
        except requests.RequestException as exc:
            print(f"Error al importar '{title}': {exc}", file=sys.stderr)
            continue

        sections = [
            {
                "titulo": "Concepto",
                "contenido": summary,
            },
            {
                "titulo": "Aplicación",
                "contenido": (
                    "Este tipo de base de datos se utiliza cuando el modelo de acceso "
                    "prioriza una forma de organización distinta a las tablas relacionales."
                ),
            },
        ]
        result = collection.update_one(
            {"titulo": title},
            {
                "$set": {
                    "titulo": title,
                    "categoria": category,
                    "resumen": summary,
                    "secciones": sections,
                    "referencias": [
                        f"Wikipedia. «{title}». Contenido disponible bajo licencia Creative Commons Attribution-ShareAlike.",
                        source_url,
                    ],
                    "fecha_actualizacion": now,
                },
                "$setOnInsert": {"fecha_creacion": now},
            },
            upsert=True,
        )
        imported += 1
        print(f"Importado/actualizado: {title}")

    print(f"Carga completada: {imported} artículos.")


if __name__ == "__main__":
    main()
