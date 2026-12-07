from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Smart Business API")

# Describe cómo es un producto
class Producto(BaseModel):
    nombre: str
    precio: float
    stock: int

# Datos de ejemplo (por ahora en memoria, sin base de datos)
productos = [
    {"id":1,"nombre":"camisa","precio":250.0,"stock":10},
    {"id":2,"nombre":"pantalon","precio":400.0,"stock":5}
]

@app.get("/")
def inicio():
    return{"Mensaje":"API de Smart Business funcionando"}

@app.get("/productos")
def listar_productos():
    return productos

@app.get("/productos/producto_id")
def obtener_producto(producto_id:int):
    for p in productos:
        if p["id"]==producto_id:
            return p
    raise HTTPException(status_code=404,detil="producto no encontrado")

@app.post("/productos")
def crear_producto(producto:Producto):
    nuevo = {
        "id":len(productos)+1,
        "nombre":producto.nombre,
        "precio":producto.precio,
        "tock":producto.stock,
    }
    productos.append(nuevo)
    return nuevo

@app.get("/inventario/total")
def total_inventario():
    total = 0
    for p in productos:
        total = total + p["precio"] * p["stock"]
    return {"total":total}
