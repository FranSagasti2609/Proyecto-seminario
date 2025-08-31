import tkinter as tk
from tkinter import messagebox
import json

# --- Funciones para cargar los datos ---
def cargar_items():
    """Carga los ítems de las preguntas desde un archivo JSON."""
    try:
        with open("items.json", "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        # En caso de error, devuelve una lista vacía para que la lógica de la UI
        # pueda manejar la situación adecuadamente.
        return []

# --- Lógica principal ---
items = cargar_items()

if not items:
    # Si la lista de preguntas está vacía, muestra una ventana de mensaje
    root = tk.Tk()
    root.withdraw()  # Oculta la ventana principal, ya que no la necesitamos
    messagebox.showerror("Error", "No se encontraron datos. Ingrese criterios a evaluar")
    root.destroy() # Cierra el proceso de Tkinter de forma segura
else:
    # Si hay preguntas, configura y ejecuta la aplicación del cuestionario
    indice_item_actual = 0
    puntaje_total = 0
    puntajeFINAL = len(items) * 4
    respuestas = {}  # Para almacenar las respuestas de cada ítem

    # --- Funciones de la aplicación ---
    def mostrar_item():
        # ... (todo el código de tu función mostrar_item) ...
        global indice_item_actual
        if indice_item_actual == 0:
            boton_anterior.pack_forget()
        else:
            boton_anterior.pack(side="left", padx=10, pady=20)
        if indice_item_actual == len(items) - 1:
            boton_siguiente.pack_forget()
            boton_finalizar.pack(side="right", padx=10, pady=20)
        else:
            boton_siguiente.pack(side="right", padx=10, pady=20)
            boton_finalizar.pack_forget()
        item_actual = items[indice_item_actual]
        etiqueta_pregunta.config(text=item_actual["pregunta"])
        for widget in frame_opciones.winfo_children():
            widget.destroy()
        for texto_opcion, valor_puntaje in item_actual["opciones"].items():
            tk.Radiobutton(
                frame_opciones,
                text=texto_opcion,
                variable=var_respuesta,
                value=valor_puntaje,
                font=("Dubai", 12)
            ).pack(anchor="w", pady=5)
        if str(indice_item_actual) in respuestas:
            var_respuesta.set(respuestas[str(indice_item_actual)])
        else:
            var_respuesta.set(0)

    def siguiente_item():
        # ... (código de la función siguiente_item) ...
        global indice_item_actual
        respuesta_actual = var_respuesta.get()
        if respuesta_actual == 0:
            messagebox.showwarning("Atención", "Por favor, selecciona una opción.")
            return
        respuestas[str(indice_item_actual)] = respuesta_actual
        indice_item_actual += 1
        if indice_item_actual < len(items):
            mostrar_item()
    
    def anterior_item():
        # ... (código de la función anterior_item) ...
        global indice_item_actual
        if indice_item_actual > 0:
            indice_item_actual -= 1
            mostrar_item()

    def finalizar_cuestionario():
        # ... (código de la función finalizar_cuestionario) ...
        global puntaje_total
        respuesta_actual = var_respuesta.get()
        if respuesta_actual == 0:
            messagebox.showwarning("Atención", "Por favor, selecciona una opción.")
            return
        respuestas[str(indice_item_actual)] = respuesta_actual
        puntaje_total = sum(respuestas.values())
        messagebox.showinfo("Cuestionario Finalizado", f"Tu puntaje total es: {puntaje_total} de {puntajeFINAL}")
        ventana.destroy()

    # --- Configuración de la Ventana Principal ---
    ventana = tk.Tk()
    ventana.title("Software de Autoconcepto e Inclusión")
    ventana.geometry("700x500")

    # --- Widgets principales ---
    var_respuesta = tk.IntVar()
    etiqueta_pregunta = tk.Label(ventana, font=("Dubai", 16), wraplength=600)
    etiqueta_pregunta.pack(pady=30)
    frame_opciones = tk.Frame(ventana)
    frame_opciones.pack()
    frame_botones = tk.Frame(ventana)
    frame_botones.pack(pady=20)
    boton_anterior = tk.Button(frame_botones, text="Anterior", command=anterior_item, font=("Dubai", 12))
    boton_siguiente = tk.Button(frame_botones, text="Siguiente", command=siguiente_item, font=("Dubai", 12))
    boton_finalizar = tk.Button(frame_botones, text="Finalizar", command=finalizar_cuestionario, font=("Dubai", 12))

    # Iniciar la aplicación
    mostrar_item()
    ventana.mainloop()