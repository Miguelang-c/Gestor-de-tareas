# 📋 Gestor de Tareas

Una aplicación web moderna y elegante para gestionar tareas diarias, construida con Flask y diseñada con una interfaz de usuario intuitiva y responsive.

## ✨ Características

- **Interfaz Moderna**: Diseño limpio con gradientes y animaciones suaves
- **Gestión Simple**: Agregar y marcar tareas como completadas
- **Diseño Responsive**: Funciona perfectamente en dispositivos móviles y de escritorio
- **Ordenamiento Inteligente**: Las tareas incompletas aparecen primero
- **Sin Base de Datos**: Almacenamiento en memoria para simplicidad
- **Interfaz en Español**: Completamente localizada al español

## 🚀 Instalación

### Prerrequisitos

- Python 3.7 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clona o descarga el proyecto**
   ```bash
   git clone https://github.com/Miguelang-c/Gestor-de-tareas.git
   cd gestor_tareas
   ```

2. **Crea un entorno virtual (recomendado)**
   ```bash
   python -m venv venv
   ```

3. **Activa el entorno virtual**
   
   **En Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   **En macOS/Linux:**
   ```bash
   source venv/bin/activate
   ```

4. **Instala las dependencias**
   ```bash
   pip install -r requirements.txt
   ```

   *Si no tienes un archivo requirements.txt, instala Flask manualmente:*
   ```bash
   pip install flask
   ```

## 🏃‍♂️ Ejecución

1. **Asegúrate de que el entorno virtual esté activado**
2. **Ejecuta la aplicación**
   ```bash
   python app.py
   ```
3. **Abre tu navegador y ve a**
   ```
   http://localhost:5000
   ```

## 📁 Estructura del Proyecto

```
gestor_tareas/
├── app.py                 # Aplicación principal de Flask
├── static/
│   └── style.css         # Estilos CSS de la aplicación
├── templates/
│   └── index.html        # Plantilla HTML principal
├── venv/                 # Entorno virtual (se crea al instalar)
└── README.md             # Este archivo
```

## 🛠️ Tecnologías Utilizadas

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3
- **Estilos**: CSS con Flexbox, Gradientes, Transiciones
- **Templates**: Jinja2 (incluido con Flask)

## 📖 Uso de la Aplicación

### Agregar una Nueva Tarea

1. Escribe el texto de tu tarea en el campo de entrada
2. Haz clic en "Agregar Tarea" o presiona Enter
3. La tarea aparecerá en la lista con estado "incompleta"

### Completar una Tarea

1. Busca la tarea que quieres marcar como completada
2. Haz clic en el botón "Completar"
3. La tarea cambiará visualmente (tachada y con borde verde)

### Organización Automática

- Las tareas incompletas aparecen primero en la lista
- Las tareas completadas se muestran al final
- Cada tarea tiene un ID único para identificación

## 🎨 Características de Diseño

### Paleta de Colores
- **Primario**: Gradiente azul a púrpura (#667eea → #764ba2)
- **Secundario**: Verde para tareas completadas (#28a745)
- **Neutros**: Grises para texto y fondos

### Efectos Visuales
- **Transiciones suaves** en todos los elementos interactivos
- **Efectos hover** con elevación y cambios de escala
- **Sombras sutiles** para profundidad visual
- **Bordes redondeados** para un look moderno

### Responsive Design
- **Breakpoint**: 768px para dispositivos móviles
- **Layout adaptativo**: Formulario vertical en móviles
- **Espaciado optimizado** para diferentes tamaños de pantalla

## 🔧 Personalización

### Modificar Colores
Edita las variables de color en `static/style.css`:
```css
/* Cambia el gradiente principal */
background: linear-gradient(135deg, #tu-color-1 0%, #tu-color-2 100%);

/* Cambia el color de tareas completadas */
border-left-color: #tu-color-verde;
```

### Agregar Nuevas Funcionalidades
Modifica `app.py` para agregar nuevas rutas y funcionalidades:
```python
@app.route('/nueva-funcionalidad')
def nueva_funcionalidad():
    # Tu código aquí
    pass
```

## 🐛 Solución de Problemas

### Error: "No module named 'flask'"
```bash
pip install flask
```

### Error: "Port already in use"
Cambia el puerto en `app.py`:
```python
app.run(debug=True, port=5001)
```

### La aplicación no se actualiza
Asegúrate de que `debug=True` esté habilitado en `app.py`

## 📱 Compatibilidad

- **Navegadores**: Chrome, Firefox, Safari, Edge (versiones modernas)
- **Dispositivos**: Desktop, Tablet, Mobile
- **Sistemas Operativos**: Windows, macOS, Linux

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Para contribuir:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 👨‍💻 Autor

**Sistema de Gestión de Tareas**
- Desarrollado como proyecto de demostración
- Creado con Flask y tecnologías web modernas

## 🙏 Agradecimientos

- **Flask**: Por proporcionar un framework web ligero y potente
- **Comunidad CSS**: Por las técnicas de diseño moderno
- **Usuarios**: Por probar y dar feedback sobre la aplicación

## 📞 Soporte

Si tienes alguna pregunta o problema:

1. Revisa la sección de "Solución de Problemas" arriba
2. Busca en los issues del proyecto
3. Crea un nuevo issue con detalles del problema

---

**¡Disfruta organizando tus tareas de manera eficiente! 🎯**
