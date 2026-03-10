#Luz Madely Atamari Huaricacha

class Tarea():
    #Atributos 
    #Constructor 
    #Metodos 

#Declaramos Atributos
 id = int
 titulo = str
 descripcion = str
 prioridad = str
 fecha_creada = str
 fecha_vencida = str
 estado = str

#Constructor
def __init__(self, id, titulo, descripcion, prioridad, fecha_creada, fecha_vencida, estado):
    self.id = id
    self.titulo = titulo
    self.descripcion = descripcion
    self.prioridad = prioridad 
    self.fecha_creada = fecha_creada
    self.fecha_vencida = fecha_vencida
    self.estado = estado

def mostrar_tarea(self):
    print("ID", self.id)
    print("Titulo", self.titulo)
    print("Descripcion", self.descripcion)
    print("Prioridad", self.prioridad)
    print("Fecha_creada", self.fecha_creada)
    print("Fecha_vencimiento", self.fecha_vencida)
    print("Estado", self.estado)

