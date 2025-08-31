import tkinter as tk
from tkinter import messagebox
import subprocess
import sys

# Función para ejecutar el script de creación de preguntas
def ejecutar_crear_preguntas():
    """Ejecuta el script 'crear_preguntas.py' en un proceso separado."""
    try:
        # Usa subprocess.Popen para ejecutar el script
        subprocess.Popen([sys.executable, "preguntas.py"])
    except FileNotFoundError:
        messagebox.showerror("Error", "No se encontró el archivo 'preguntas.py'.")

# Función para ejecutar el script del cuestionario
def ejecutar_cuestionario():
    """Ejecuta el script 'main.py' en un proceso separado."""
    try:
        # Usa subprocess.Popen para ejecutar el script
        subprocess.Popen([sys.executable, "cuestionario.py"])
    except FileNotFoundError:
        messagebox.showerror("Error", "No se encontró el archivo 'cuestionario.py'.")

# --- Configuración de la ventana principal (controlador) ---
ventana_controlador = tk.Tk()
ventana_controlador.title("Controlador del Software de Inclusión")
ventana_controlador.geometry("400x200")
ventana_controlador.resizable(False, False)

# Etiqueta de bienvenida
etiqueta = tk.Label(ventana_controlador, text="Seleccione una opción:", font=("Dubai", 14))
etiqueta.pack(pady=20)

# Botón para crear preguntas
boton_crear = tk.Button(ventana_controlador, text="Crear criterios", command=ejecutar_crear_preguntas, font=("Dubai", 12))
boton_crear.pack(pady=10)

# Botón para realizar el cuestionario
boton_realizar = tk.Button(ventana_controlador, text="Realizar Cuestionario", command=ejecutar_cuestionario, font=("Dubai", 12))
boton_realizar.pack(pady=10)

# Iniciar el bucle de la aplicación
ventana_controlador.mainloop()