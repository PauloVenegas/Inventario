import json
import unicodedata
from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

app = FastAPI()

with open("catalogo.json", encoding="utf-8") as archivo:
    catalogo = json.load(archivo)


def normalizar(texto: str) -> str:
    """Minúsculas y sin acentos, para que 'bujia' encuentre 'Bujía'."""
    texto = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in texto if unicodedata.category(c) != "Mn")


@app.get("/")
def inicio():
    return FileResponse("demo.html")


@app.get("/api")
def mensaje():
    return {"mensaje": "Consulta de inventario de Refaccionaria Del Centro"}


@app.get("/productos")
def listar_productos(q: Optional[str] = None):
    # Sin búsqueda: devuelve todo. Con ?q=: busca por parte del nombre.
    if not q or not q.strip():
        return catalogo
    palabras = normalizar(q).split()
    resultados = []
    for producto in catalogo:
        texto = normalizar(f"{producto['nombre']} {producto['marca']}")
        if all(palabra in texto for palabra in palabras):
            resultados.append(producto)
    return resultados


@app.get("/productos/{clave}")
def buscar_producto(clave: str):
    for producto in catalogo:
        if producto["clave"] == clave:
            return producto
    raise HTTPException(status_code=404, detail="Producto no encontrado")
