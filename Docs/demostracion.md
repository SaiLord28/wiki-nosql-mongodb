# Guía breve de demostración

1. Ejecutar `docker compose up -d --build`.
2. Instalar las dependencias de Python: `python -m pip install -r requirements.txt`.
3. Cargar los datos: `python scripts/seed_from_wikipedia.py`.
4. Abrir `http://localhost:5000`.
5. Buscar `MongoDB` o filtrar por `Documentales`.
6. Crear un artículo nuevo desde el navegador.
7. Verificar el documento con MongoDB Compass o desde `/api/articulos`.
8. Editar el artículo y reiniciar la aplicación.
9. Confirmar que el cambio persiste.
10. Eliminar el artículo y comprobar que desaparece del catálogo y de la API.
