from pydantic import BaseModel, ConfigDict


# Lo que debe mandar quien crea una tarea: su texto y a quién pertenece.
class TareaCrear(BaseModel):
    descripcion: str
    alumno_id: int
    completada: bool = False


# Lo que debe mandar quien cambia una tarea: el texto y si ya está completada.
class TareaActualizar(BaseModel):
    descripcion: str
    completada: bool


# Lo que devuelve la API de una tarea: todo lo que tiene la tabla.
class TareaLeer(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    descripcion: str
    completada: bool
    tipo: str
    fecha_limite: str | None
    alumno_id: int