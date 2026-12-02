"""Carga los metadatos de la biblioteca académica en MongoDB."""

import json
import os
from pathlib import Path

from pymongo import MongoClient, ReplaceOne


def main():
    datos = Path(__file__).with_name("publicaciones.json")
    publicaciones = json.loads(datos.read_text(encoding="utf-8"))
    uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    database = os.getenv("MONGO_DB", "wiki_nosql")
    with MongoClient(uri, serverSelectionTimeoutMS=5000) as client:
        collection = client[database].publicaciones
        collection.create_index("temas")
        collection.bulk_write([
            ReplaceOne({"_id": publicacion["_id"]}, publicacion, upsert=True)
            for publicacion in publicaciones
        ])
    print(f"Biblioteca cargada: {len(publicaciones)} publicaciones.")


if __name__ == "__main__":
    main()
