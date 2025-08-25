#Crea un esqueleto de aplicacion de Flask simple 
from flask import Flask, request, redirect, render_template
app = Flask(__name__)

tareas=[]
siguiente_id=1

def agregar_tarea(texto):
    """
    Agrega una nueva tarea a la lista de tareas.
    
    Args:
        texto (str): El texto descriptivo de la tarea a agregar.
        
    Returns:
        None
        
    Note:
        Asigna automáticamente un ID único incremental a cada nueva tarea.
        Las tareas se crean con estado 'hecho' = False (incompletas).
    """
    global siguiente_id
    tareas.append({'id':siguiente_id,'texto':texto,'hecho':False})#hecho = completada
    siguiente_id+=1
    
def completar_tarea(id):
    """
    Marca una tarea como completada basándose en su ID.
    
    Args:
        id (int): El ID único de la tarea a marcar como completada.
        
    Returns:
        None
        
    Note:
        Cambia el estado 'hecho' de la tarea de False a True.
        Si no se encuentra la tarea con el ID especificado, no se realiza ninguna acción.
    """
    for tarea in tareas:
        if tarea['id']==id:
            tarea['hecho']=True #hecho = completada
            break

@app.route('/')
def index():
    """
    Ruta principal que muestra la página de inicio con todas las tareas.
    
    Returns:
        str: HTML renderizado de la plantilla index.html con las tareas ordenadas.
        
    Note:
        Las tareas se ordenan con las incompletas primero, seguidas por las completadas.
        Utiliza la función sorted() con una clave lambda para el ordenamiento.
    """
    #ordenar tareas: incompletas primero, luego completadas
    tareas_ordenadas=sorted(tareas, key=lambda t: t['hecho']) 
    return render_template('index.html', tareas=tareas_ordenadas)

@app.route('/agregar', methods=['POST'])
def agregar():
    """
    Ruta POST para agregar una nueva tarea desde el formulario.
    
    Returns:
        str: Redirección a la página principal después de agregar la tarea.
        
    Note:
        Solo procesa la tarea si se proporciona texto en el formulario.
        Utiliza la función agregar_tarea() para añadir la tarea a la lista.
    """
    texto_tarea=request.form.get('texto_tarea')
    if texto_tarea:
        agregar_tarea(texto_tarea)
    return redirect('/')

@app.route('/completar/<int:id>')
def completar(id):
    """
    Ruta GET para marcar una tarea como completada.
    
    Args:
        id (int): El ID de la tarea a completar, extraído de la URL.
        
    Returns:
        str: Redirección a la página principal después de completar la tarea.
        
    Note:
        Utiliza la función completar_tarea() para cambiar el estado de la tarea.
        El ID se convierte automáticamente a entero por Flask.
    """
    completar_tarea(id)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)








