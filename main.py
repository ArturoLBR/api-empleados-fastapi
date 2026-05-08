from fastapi import FastAPI, HTTPException
from modelos import Empleado, Gerente
from pydantic import BaseModel


app=FastAPI()

#Pydantic  Esquema para crear un Empleado  
class EmpleadoCreate (BaseModel):
    nombre:str
    apellido:str
    salario:float
    departamento: str
    bono: float = 0.0  
    tipo: str 


class AumentoSchema(BaseModel):
    porcentaje: float


next_id = 1

db_empleados=[]


# --- Endpoints empleados ---
@app.post("/empleados")
def crear_empleado(datos: EmpleadoCreate):
    global next_id

    if datos.tipo == "gerente":
        nuevo = Gerente(next_id, datos.nombre, datos.apellido, datos.salario, datos.departamento, datos.bono)
    elif datos.tipo == "empleado":
        nuevo = Empleado(next_id, datos.nombre, datos.apellido, datos.salario, datos.departamento)
    else:
        raise HTTPException(status_code=400, detail=f"Tipo '{datos.tipo}' no válido")

    db_empleados.append(nuevo)
    next_id += 1
    return nuevo.to_dict()


#OBtiene todos los empleados
@app.get("/empleados")
def obtener_empleados():
    return [e.to_dict() for e in db_empleados]



@app.get("/empleados/{id}")
def obtener_empleado(id: int):
    for e in db_empleados:
        if e.id == id:
            return e.to_dict()
    raise HTTPException(status_code=404, detail="Empleado no encontrado")


#Busca un empleado por ID, le aplica un aumento de salario y devuelve los datos actualizados
@app.put("/empleados/{id}/aumento")
def aplicar_aumento(id: int, datos: AumentoSchema):
    for e in db_empleados:
        if e.id == id:
            e.aplicar_aumento(datos.porcentaje) #   llama el método de modelos.py
            return e.to_dict()
    raise HTTPException(status_code=404, detail="Empleado no encontrado")  