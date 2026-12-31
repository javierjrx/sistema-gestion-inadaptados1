# Límite conocido: GET /tareas/{id} con un id que no existe devuelve 500 en vez de
# un aviso claro. La consulta no encuentra nada y el molde de salida no puede armar
# la respuesta. Lo mismo pasa con PUT y DELETE. Pendiente de resolver.

from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from Base_de_datos import obtener_sesion
from esquemas import TareaActualizar, TareaCrear, TareaLeer
from Modelos_Mapeado import Tarea

app = FastAPI(title="Sistema de Gestión de Inadaptados", version="7")


@app.get("/")
def raiz():
    return {"mensaje": "Sistema de Gestión de Inadaptados, en línea"}


@app.get("/tareas", response_model=list[TareaLeer])
def listar_tareas(sesion: Session = Depends(obtener_sesion)):
    return sesion.query(Tarea).order_by(Tarea.id).all()


@app.get("/tareas/{tarea_id}", response_model=TareaLeer)
def ver_tarea(tarea_id: int, sesion: Session = Depends(obtener_sesion)):
    return sesion.get(Tarea, tarea_id)


@app.post("/tareas", status_code=201, response_model=TareaLeer)
def crear_tarea(datos: TareaCrear, sesion: Session = Depends(obtener_sesion)):
    tarea = Tarea(**datos.model_dump())
    sesion.add(tarea)
    sesion.commit()
    sesion.refresh(tarea)
    return tarea


@app.put("/tareas/{tarea_id}", response_model=TareaLeer)
def actualizar_tarea(
    tarea_id: int, datos: TareaActualizar, sesion: Session = Depends(obtener_sesion)
):
    tarea = sesion.get(Tarea, tarea_id)
    tarea.descripcion = datos.descripcion
    tarea.completada = datos.completada
    sesion.commit()
    sesion.refresh(tarea)
    return tarea


@app.delete("/tareas/{tarea_id}", status_code=204)
def borrar_tarea(tarea_id: int, sesion: Session = Depends(obtener_sesion)):
    tarea = sesion.get(Tarea, tarea_id)
    sesion.delete(tarea)
    sesion.commit()
    return None