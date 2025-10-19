# 📝 Gestor de Tareas en Python

Un proyecto simple y funcional creado en **Python**, pensado para practicar estructuras de datos, manejo de archivos y lógica de programación.  
Permite **agregar, mostrar, completar y eliminar tareas** desde la terminal.

---

## 🚀 Características

✅ Añadir nuevas tareas  
✅ Marcar tareas como completadas  
✅ Eliminar tareas  
✅ Mostrar la lista completa de tareas  
✅ Guardado automático en archivo `.txt`

---

## 🧰 Requisitos

Este proyecto usa solo la librería estándar de Python, por lo tanto **no requiere instalaciones adicionales**.

Pero si usas la versión mejorada con colores, instala la librería `rich`:

```bash
pip install rich
O instala desde el archivo de dependencias:

bash
Copiar código
pip install -r requirements.txt
🗂 Estructura del proyecto
bash
Copiar código
gestor_tareas/
│
├── gestor_tareas.py        # Código principal del programa
├── tareas.txt              # Archivo donde se guardan las tareas
├── requirements.txt        # Dependencias (opcional)
└── README.md               # Este archivo
💻 Cómo usarlo
Clona este repositorio o descarga los archivos.

Abre la carpeta del proyecto en VS Code.

Activa tu entorno virtual (opcional):

bash
Copiar código
python -m venv venv
source venv/bin/activate   # En Mac / Linux
venv\Scripts\activate      # En Windows
Ejecuta el programa:

bash
Copiar código
python gestor_tareas.py
Sigue las instrucciones del menú.

🧪 Ejemplo de uso
text
Copiar código
=== GESTOR DE TAREAS ===
1. Agregar tarea
2. Mostrar tareas
3. Completar tarea
4. Eliminar tarea
5. Salir
-------------------------
Elige una opción: 1
Ingresa la nueva tarea: Terminar el proyecto de Python
✅ Tarea agregada con éxito.
🎨 Versión con colores (opcional)
Si tienes instalada la librería rich, el programa mostrará los menús y mensajes con colores, paneles y texto resaltado, para hacerlo más divertido y visual.

👩‍💻 Autor
Myle Urdaneta Córdoba
Proyecto educativo creado como práctica de programación en Python.
📘 Ideal para clases, portafolios y ejercicios de lógica.

📄 Licencia
Este proyecto es de uso libre con fines educativos.