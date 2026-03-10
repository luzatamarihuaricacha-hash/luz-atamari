#Luz Madely Atamari Huaricacha

from tarea import Tarea

class ManejoArchivos:
    
    def __init__(self):
        self.tareas = []

    def crear_tarea(self):

        id = len(self.tareas) + 1

        titulo = input("Titulo: ")
        descripcion = input("Descripcion: ")
        prioridad = input("Prioridad (Alta/Media/Baja): ")
        fecha_creada = input("Fecha Entregada (YYYY-MM-DD): ")
        fecha_vencida = input("Fecha de Vencimiento (YYYY-MM-DD): ")
        estado = input ("Estado (Pendiente - En Proceso - Completada)")

        tarea = Tarea(id, titulo, descripcion, prioridad, fecha_creada, fecha_vencida, estado)

        self.tareas.append(tarea)

        print("Tarea creada correctamente")

    def mostrar_tareas(self):

        if not self.tareas:
            print("No hay tareas registradas")
            return

        for tarea in self.tareas:
            tarea.mostrar()

    def actualizar_tarea(self):

        id_tarea = int(input("ID de la tarea: "))

        for tarea in self.tareas:

            if tarea.id == id_tarea:

                tarea.titulo = input("Nuevo titulo: ")
                tarea.descripcion = input("Nueva descripcion: ")
                tarea.prioridad = input("Nueva prioridad: ")
                tarea.fecha_creada = input("Nueva fecha de entrega: ")
                tarea.fecha_vencida = input("Nueva fecha de vencimiento")
                tarea.estado = input("Nuevo estado: ")

                print("Tarea actualizada")
                return

        print("Tarea no encontrada")

    def eliminar_tarea(self):

        id_tarea = int(input("ID de la tarea a eliminar: "))

        for tarea in self.tareas:

            if tarea.id == id_tarea:

                self.tareas.remove(tarea)

                print("Tarea eliminada")
                return

        print("Tarea no encontrada")
