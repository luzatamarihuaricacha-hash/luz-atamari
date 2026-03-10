#Luz Madely Atamari Huaricacha
from tarea import Tarea 
from manejo_archivos import ManejoArchivos

class Principal:
    
    def __init__(self):
        self.gestor = ManejoArchivos()

    def mostrar_menu(self):

        while True:
            print(" BIENVENIDO AL SISTEMA ")
            print("===================================")
            print("--- SISTEMA DE GESTION DE TAREAS ---")
            print("1. Crear tarea")
            print("2. Ver tareas")
            print("3. Actualizar tarea")
            print("4. Eliminar tarea")
            print("5. Salir")

            opcion = input("Seleccione una opcion: ")

            if opcion == "1":
                self.gestor.crear_tarea()

            elif opcion == "2":
                self.gestor.mostrar_tareas()

            elif opcion == "3":
                self.gestor.actualizar_tarea()

            elif opcion == "4":
                self.gestor.eliminar_tarea()

            elif opcion == "5":
                print("Saliendo del sistema...")
                break

            else:
                print("Opcion invalida")

app = Principal()
app.mostrar_menu()

