"""Carga 30 artículos académicos usando fuentes abiertas."""

import os
import sys
import time
from datetime import datetime, timezone

import requests
from pymongo import ASCENDING, MongoClient


ARTICLES = [
    ("MongoDB", "Documentales", "https://www.mongodb.com/docs/"),
    ("Base de datos documental", "Documentales", ""),
    ("CouchDB", "Documentales", "https://docs.couchdb.org/"),
    ("Base de datos relacional", "Comparaciones", "https://en.wikipedia.org/wiki/Relational_database"),
    ("Amazon DynamoDB", "Documentales", "https://docs.aws.amazon.com/dynamodb/"),
    ("Series temporales", "Series temporales", ""),
    ("Elasticsearch", "Series temporales", "https://www.elastic.co/docs"),
    ("Prometheus", "Series temporales", "https://prometheus.io/docs/"),
    ("PostgreSQL", "Series temporales", "https://www.postgresql.org/docs/"),
    ("Apache Cassandra", "Arquitectura", "https://cassandra.apache.org/doc/latest/"),
    ("Apache HBase", "Arquitectura", "https://hbase.apache.org/book.html"),
    ("Base de datos orientada a grafos", "Grafos", ""),
    ("Teoría de grafos", "Grafos", ""),
    ("Apache Solr", "Grafos", "https://solr.apache.org/docs/"),
    ("Base de datos clave-valor", "Clave-valor", ""),
    ("Tabla hash", "Clave-valor", ""),
    ("Memcached", "Clave-valor", "https://memcached.org/"),
    ("BigTable", "Arquitectura", "https://cloud.google.com/bigtable/docs"),
    ("Teorema CAP", "Comparaciones", ""),
    ("Consistencia", "Comparaciones", ""),
    ("Fragmentacion", "Arquitectura", ""),
    ("Replicacion", "Arquitectura", ""),
    ("MapReduce", "Arquitectura", ""),
    ("Apache Hadoop", "Arquitectura", "https://hadoop.apache.org/docs/current/"),
    ("JSON", "Comparaciones", ""),
    ("BSON", "Documentales", "https://bsonspec.org/spec.html"),
    ("ACID", "Comparaciones", ""),
    ("Base de datos distribuida", "Arquitectura", ""),
    ("NoSQL", "Comparaciones", ""),
    ("SQL", "Comparaciones", ""),
]


def get_summaries(titles):
    url = "https://es.wikipedia.org/w/api.php"
    headers = {
        "User-Agent": "WikiNoSQLAcademicProject/1.0 (educational use)"
    }
    summaries = {}
    for start in range(0, len(titles), 10):
        batch = titles[start:start + 10]
        response = requests.get(
            url,
            params={
                "action": "query",
                "prop": "extracts|info",
                "exintro": 1,
                "explaintext": 1,
                "inprop": "url",
                "titles": "|".join(batch),
                "format": "json",
                "formatversion": 2,
            },
            headers=headers,
            timeout=20,
        )
        response.raise_for_status()
        data = response.json()
        for page in data["query"]["pages"]:
            if "extract" in page and "missing" not in page:
                summaries[page["title"]] = (
                    page["extract"][:900],
                    page["fullurl"],
                )
        if start + 10 < len(titles):
            time.sleep(1)
    return summaries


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
    try:
        summaries = get_summaries([title for title, _, _ in ARTICLES])
    except requests.RequestException as exc:
        print(f"Error al consultar Wikipedia: {exc}", file=sys.stderr)
        summaries = {}

    for title, category, official_url in ARTICLES:
        if title not in summaries:
            print(f"No se encontró una página abierta para '{title}'.", file=sys.stderr)
            continue
        summary, source_url = summaries[title]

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
                        *([official_url] if official_url else []),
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
