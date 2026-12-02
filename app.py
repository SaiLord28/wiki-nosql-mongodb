import os
import re
from datetime import datetime, timezone
from functools import wraps

from bson import ObjectId
from bson.errors import InvalidId
from flask import Flask, flash, jsonify, redirect, render_template, request, url_for
from pymongo import ASCENDING, MongoClient
from pymongo.errors import PyMongoError


app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "desarrollo-local-cambiar-en-produccion")

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
MONGO_DB = os.getenv("MONGO_DB", "wiki_nosql")

mongo_client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=2000)
mongo_db = mongo_client[MONGO_DB]
articulos = mongo_db.articulos
publicaciones = mongo_db.publicaciones


def mongo_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        try:
            mongo_client.admin.command("ping")
        except PyMongoError:
            return render_template(
                "error.html",
                title="MongoDB no está disponible",
                message=(
                    "No se pudo conectar con MongoDB. Inicia el servicio con "
                    "`docker compose up -d mongo` y vuelve a cargar la página."
                ),
            ), 503
        return view(*args, **kwargs)
    return wrapped


@app.context_processor
def categories():
    try:
        category_list = articulos.distinct("categoria")
    except PyMongoError:
        category_list = []
    return {"categorias": sorted(category_list)}


@app.route("/")
@mongo_required
def index():
    query = request.args.get("q", "").strip()
    categoria = request.args.get("categoria", "").strip()

    filtros = {}
    if query:
        filtros["$or"] = [
            {"titulo": {"$regex": query, "$options": "i"}},
            {"resumen": {"$regex": query, "$options": "i"}},
        ]
    if categoria:
        filtros["categoria"] = categoria

    articulos_lista = list(
        articulos.find(filtros).sort([("titulo", ASCENDING)])
    )
    return render_template(
        "index.html",
        articulos=articulos_lista,
        query=query,
        categoria=categoria,
    )


@app.route("/articulos/nuevo", methods=["GET", "POST"])
@mongo_required
def nuevo():
    if request.method == "POST":
        resultado = _guardar_desde_formulario()
        if resultado[0]:
            flash("Artículo creado correctamente.", "success")
            return redirect(url_for("detalle", articulo_id=str(resultado[1])))
        return render_template(
            "form.html",
            articulo=None,
            errors=resultado[1],
            form=request.form,
            action=url_for("nuevo"),
        ), 400
    return render_template("form.html", articulo=None, form=None, errors={}, action=url_for("nuevo"))


@app.route("/articulos/<articulo_id>")
@mongo_required
def detalle(articulo_id):
    try:
        articulo = articulos.find_one({"_id": ObjectId(articulo_id)})
    except InvalidId:
        articulo = None
    if articulo is None:
        return render_template(
            "error.html",
            title="Artículo no encontrado",
            message="El artículo solicitado no existe o fue eliminado.",
        ), 404
    relacionadas = list(publicaciones.find({"temas": articulo["titulo"]}).sort("anio", -1))
    return render_template("detalle.html", articulo=articulo, publicaciones=relacionadas)


@app.route("/biblioteca")
@mongo_required
def biblioteca():
    campos = {"tema": "temas", "anio": "anio", "tipo": "tipo", "idioma": "idioma"}
    filtros_activos = {campo: request.args.get(campo, "").strip() for campo in campos}
    filtros = {}
    for campo, campo_db in campos.items():
        valor = filtros_activos[campo]
        if valor:
            filtros[campo_db] = int(valor) if campo == "anio" and re.fullmatch(r"[0-9]{4}", valor) else valor

    query = request.args.get("q", "").strip()
    if query:
        patron = {"$regex": re.escape(query), "$options": "i"}
        filtros["$or"] = [{campo: patron} for campo in ("titulo", "autores", "resumen", "temas")]

    return render_template(
        "biblioteca.html",
        publicaciones=list(publicaciones.find(filtros).sort([("anio", -1), ("titulo", ASCENDING)])),
        opciones={
            "tema": sorted(publicaciones.distinct("temas")),
            "anio": sorted(publicaciones.distinct("anio"), reverse=True),
            "tipo": sorted(publicaciones.distinct("tipo")),
            "idioma": sorted(publicaciones.distinct("idioma")),
        },
        filtros=filtros_activos,
        query=query,
    )


@app.route("/articulos/<articulo_id>/editar", methods=["GET", "POST"])
@mongo_required
def editar(articulo_id):
    try:
        oid = ObjectId(articulo_id)
    except InvalidId:
        return render_template(
            "error.html",
            title="Artículo no válido",
            message="El identificador del artículo no es válido.",
        ), 404

    articulo = articulos.find_one({"_id": oid})
    if articulo is None:
        return render_template(
            "error.html",
            title="Artículo no encontrado",
            message="El artículo solicitado no existe o fue eliminado.",
        ), 404

    if request.method == "POST":
        resultado = _guardar_desde_formulario(oid)
        if resultado[0]:
            flash("Artículo actualizado correctamente.", "success")
            return redirect(url_for("detalle", articulo_id=articulo_id))
        return render_template(
            "form.html",
            articulo=articulo,
            errors=resultado[1],
            form=request.form,
            action=url_for("editar", articulo_id=articulo_id),
        ), 400
    return render_template(
        "form.html",
        articulo=articulo,
        form=None,
        errors={},
        action=url_for("editar", articulo_id=articulo_id),
    )


@app.route("/articulos/<articulo_id>/eliminar", methods=["POST"])
@mongo_required
def eliminar(articulo_id):
    try:
        oid = ObjectId(articulo_id)
    except InvalidId:
        flash("El identificador del artículo no es válido.", "danger")
        return redirect(url_for("index"))

    eliminado = articulos.delete_one({"_id": oid})
    if eliminado.deleted_count:
        flash("Artículo eliminado correctamente.", "success")
    else:
        flash("El artículo ya no existe.", "warning")
    return redirect(url_for("index"))


@app.route("/api/articulos")
@mongo_required
def api_articulos():
    lista = []
    for articulo in articulos.find({}, {"secciones": 0, "referencias": 0}).sort("titulo", ASCENDING):
        articulo["_id"] = str(articulo["_id"])
        lista.append(articulo)
    return jsonify(lista)


def _guardar_desde_formulario(oid=None):
    titulo = request.form.get("titulo", "").strip()
    categoria = request.form.get("categoria", "").strip()
    resumen = request.form.get("resumen", "").strip()
    secciones_texto = request.form.get("secciones", "").strip()
    referencias_texto = request.form.get("referencias", "").strip()

    errors = {}
    if len(titulo) < 3:
        errors["titulo"] = "El título debe tener al menos 3 caracteres."
    if not categoria:
        errors["categoria"] = "Selecciona una categoría."
    if len(resumen) < 20:
        errors["resumen"] = "El resumen debe tener al menos 20 caracteres."

    secciones = []
    for bloque in secciones_texto.split("\n\n"):
        if ":" not in bloque:
            continue
        encabezado, contenido = bloque.split(":", 1)
        if encabezado.strip() and contenido.strip():
            secciones.append({
                "titulo": encabezado.strip(),
                "contenido": contenido.strip(),
            })

    referencias = [
        linea.strip()
        for linea in referencias_texto.splitlines()
        if linea.strip()
    ]

    if not secciones:
        errors["secciones"] = "Añade al menos una sección con formato 'Título: contenido'."
    if not referencias:
        errors["referencias"] = "Añade al menos una referencia."
    if errors:
        return False, errors

    ahora = datetime.now(timezone.utc)
    documento = {
        "titulo": titulo,
        "categoria": categoria,
        "resumen": resumen,
        "secciones": secciones,
        "referencias": referencias,
        "fecha_actualizacion": ahora,
    }

    if oid is None:
        documento["fecha_creacion"] = ahora
        resultado = articulos.insert_one(documento)
        return True, resultado.inserted_id

    articulos.update_one({"_id": oid}, {"$set": documento})
    return True, oid


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
