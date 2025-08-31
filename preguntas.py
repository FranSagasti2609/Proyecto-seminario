import tkinter as tk
from tkinter import messagebox
import json

# --- Funciones para manejar la interfaz de creación de preguntas ---
def guardar_pregunta():
    """Guarda la pregunta y las opciones ingresadas en un archivo JSON."""
    pregunta = entry_pregunta.get()
    
    # Obtener el puntaje de las opciones
    opciones = {
        "Muy en desacuerdo": 1,
        "En desacuerdo": 2,
        "De acuerdo": 3,
        "Muy de acuerdo": 4
    }

    if not pregunta:
        messagebox.showwarning("Error", "Por favor, ingrese el texto de la pregunta.")
        return

    # Crear el diccionario para el nuevo ítem
    nuevo_item = {
        "pregunta": pregunta,
        "opciones": opciones
    }

    try:
        # Cargar los ítems existentes desde el archivo
        with open("items.json", "r") as file:
            items_existentes = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        # Si el archivo no existe o está vacío, empezar con una lista vacía
        items_existentes = []

    # Agregar el nuevo ítem
    items_existentes.append(nuevo_item)

    # Guardar la lista actualizada en el archivo JSON
    with open("items.json", "w") as file:
        json.dump(items_existentes, file, indent=4)

    messagebox.showinfo("Éxito", "¡Pregunta guardada correctamente!")
    entry_pregunta.delete(0, tk.END) # Limpiar el campo de texto

def borrar_preguntas():
    """Elimina todas las preguntas del archivo items.json."""
    # Pide confirmación antes de borrar
    respuesta = messagebox.askyesno("Confirmar", "¿Está seguro de que desea borrar TODAS las preguntas?")
    if respuesta:
        try:
            with open("items.json", "w") as file:
                # Escribe una lista vacía para borrar todo el contenido
                json.dump([], file)
            messagebox.showinfo("Éxito", "Todas las preguntas han sido borradas.")
        except IOError:
            messagebox.showerror("Error", "No se pudo acceder al archivo.")

# --- Configuración de la Ventana del Profesor ---
ventana_profesor = tk.Tk()
ventana_profesor.title("Creación de Preguntas (Modo Profesor)")
ventana_profesor.geometry("550x350")
ventana_profesor.resizable(False, False)

# --- Widgets ---
tk.Label(ventana_profesor, text="Ingrese un nuevo criterio:", font=("Dubai", 14)).pack(pady=10)
entry_pregunta = tk.Entry(ventana_profesor, width=60, font=("Dubai", 12))
entry_pregunta.pack(pady=5)

boton_guardar = tk.Button(ventana_profesor, text="Guardar", command=guardar_pregunta, font=("Dubai", 12))
boton_guardar.pack(pady=20)

# Nuevo botón para borrar preguntas
boton_borrar = tk.Button(ventana_profesor, text="Borrar criterios", command=borrar_preguntas, font=("Dubai", 12), bg="#ffcccc", activebackground="#ff9999")
boton_borrar.pack(pady=10)

boton_iniciar_cuestionario = tk.Button(ventana_profesor, text="Finalizar", command=ventana_profesor.destroy, font=("Dubai", 12))
boton_iniciar_cuestionario.pack(pady=10)

ventana_profesor.mainloop()