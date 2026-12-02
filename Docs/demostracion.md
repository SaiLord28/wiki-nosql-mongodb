# Guía breve de demostración

1. Ejecutar `docker compose up -d --build --wait`.
2. Si es una base nueva, ejecutar `docker compose exec -T web python scripts/seed_from_wikipedia.py`.
3. Abrir [la wiki local](http://localhost:5000/) y buscar `MongoDB` o filtrar por `Documentales`.
4. Crear una ficha de prueba con una URL completa en **Referencias**.
5. Verificar el documento en MongoDB con `docker compose exec mongo mongosh wiki_nosql` y `db.articulos.findOne({ titulo: "Título de prueba" })`.
6. Editar la ficha, reiniciar Flask con `docker compose restart web` y comprobar que conserva el cambio y la referencia.
7. Eliminar la ficha de prueba y verificar que desaparece del Catálogo y de MongoDB.
