import json
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

app = FastAPI()

with open("catalogo.json", encoding="utf-8") as archivo:
    catalogo = json.load(archivo)


@app.get("/")
def inicio():
    # Página de demostración
    return FileResponse("demo.html")


@app.get("/api")
def mensaje():
    return {"mensaje": "Consulta de inventario de Refaccionaria Del Centro"}


@app.get("/productos")
def listar_productos():
    return catalogo


@app.get("/productos/{clave}")
def buscar_producto(clave: str):
    for producto in catalogo:
        if producto["clave"] == clave:
            return producto
    raise HTTPException(status_code=404, detail="Producto no encontrado")
