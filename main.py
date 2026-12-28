from Base_de_datos import Sesion
from gestor import GestorDeTareas
from Modelos_Mapeado import Alumno, Curso, Inscripcion
from excepciones import TareaNoEncontradaError

sesion = Sesion()

karla = Alumno(nombre="Karla Pedroza", email="karla@inadaptados.mx")
emiliano = Alumno(nombre="Emiliano Rangel", email="emiliano@inadaptados.mx")
sesion.add_all([karla, emiliano])
sesion.commit()

gestor = GestorDeTareas(sesion)
primera = gestor.agregar_tarea("Enviar el reporte semanal a Contabilidad", karla.id)
gestor.agregar_urgente("Pagar a los proveedores", "viernes", karla.id)
gestor.marcar_completada(primera.id)
gestor.listar_tareas()
print("Pendientes:", gestor.total_pendientes())

try:
    gestor.marcar_completada(9999)
except TareaNoEncontradaError as error:
    print("Aviso:", error)

print(f"{karla.nombre}: {len(karla.tareas)} tareas")
for tarea in karla.tareas:
    print("  -", tarea.mostrar(), "| dueño:", tarea.alumno.nombre)

python_basico = Curso(nombre="Python básico", profesor="Rodrigo Delgado")
bases_de_datos = Curso(nombre="Bases de datos", profesor="Ana Cardona")
sesion.add_all([python_basico, bases_de_datos])
sesion.commit()

sesion.add_all(
    [
        Inscripcion(alumno_id=karla.id, curso_id=python_basico.id),
        Inscripcion(alumno_id=karla.id, curso_id=bases_de_datos.id),
        Inscripcion(alumno_id=emiliano.id, curso_id=python_basico.id),
    ]
)
sesion.commit()

print("Cursos de", karla.nombre + ":", [curso.nombre for curso in karla.cursos])
print(
    "Alumnos de",
    python_basico.nombre + ":",
    [alumno.nombre for alumno in python_basico.alumnos],
)

sesion.close()