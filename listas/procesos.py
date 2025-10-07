import threading
import time
import random
import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Estados posibles
ESTADOS = ["Nuevo", "Listo", "Ejecución", "Bloqueado", "Terminado"]
procesos = []
labels = []  # Lista dinámica de etiquetas
lock = threading.Lock()  # Para sincronizar acceso a estado_contador

# Contadores de estado
estado_contador = {estado: 0 for estado in ESTADOS}

# Definimos el proceso
class Proceso(threading.Thread):
    def __init__(self, nombre, prioridad, tiempo, ciclo):
        super().__init__()
        self.nombre = nombre
        self.prioridad = prioridad
        self.tiempo = tiempo
        self.ciclo = ciclo
        self.estado = "Nuevo"

    def run(self):
        self.cambiar_estado("Listo")
        time.sleep(random.randint(1, 3))

        self.cambiar_estado("Ejecución")
        time.sleep(self.tiempo)

        if random.random() > 0.7:  # Simula bloqueo
            self.cambiar_estado("Bloqueado")
            time.sleep(2)

        self.cambiar_estado("Terminado")

    def cambiar_estado(self, nuevo_estado):
        with lock:  # Asegura acceso seguro a estado_contador
            estado_contador[self.estado] -= 1
            self.estado = nuevo_estado
            estado_contador[nuevo_estado] += 1
        root.after(0, actualizar_interfaz)  # Ejecutar en el hilo principal
        root.after(0, actualizar_grafico)

# Función para iniciar los procesos
def iniciar_procesos():
    for i in range(5):  # Se crean 5 procesos para probar
        proceso = Proceso(f"Proceso-{i+1}", random.randint(1, 5), random.randint(2, 5), 1)
        procesos.append(proceso)
        
        # Asegurar sincronización
        with lock:
            estado_contador["Nuevo"] += 1
        
        # Crear etiqueta para cada proceso
        label = tk.Label(frame, text=f"{proceso.nombre}: Nuevo", font=("Arial", 12))
        label.pack()
        labels.append(label)  # Agregar etiqueta a la lista

        proceso.start()
    actualizar_interfaz()
    actualizar_grafico()

# Función para actualizar la interfaz
def actualizar_interfaz():
    for i, proceso in enumerate(procesos):
        if i < len(labels):  # Verifica que no exceda el rango
            labels[i].config(text=f"{proceso.nombre}: {proceso.estado}")
    total_procesos = sum(estado_contador.values())
    cpu_usage = round((estado_contador["Ejecución"] / max(1, total_procesos)) * 100, 2)
    mem_usage = round((total_procesos / 10) * 100, 2)
    stats_label.config(text=f"CPU: {cpu_usage}% | Memoria: {mem_usage}%")
    root.update_idletasks()

# Función para actualizar el gráfico
def actualizar_grafico():
    ax.clear()
    with lock:
        ax.bar(ESTADOS, [estado_contador[estado] for estado in ESTADOS], color=['blue', 'green', 'red', 'orange', 'gray'])
    ax.set_title("Procesos en cada estado")
    ax.set_ylabel("Cantidad de procesos")
    canvas.draw()

# Interfaz gráfica
root = tk.Tk()
root.title("Simulación de Procesos")

frame = tk.Frame(root)
frame.pack(side=tk.LEFT, padx=20, pady=20)

stats_label = tk.Label(frame, text="CPU: 0% | Memoria: 0%", font=("Arial", 12, "bold"))
stats_label.pack(pady=10)

btn = tk.Button(frame, text="Iniciar", command=iniciar_procesos, font=("Arial", 12, "bold"))
btn.pack()

# Gráfica de procesos en cada estado
fig, ax = plt.subplots(figsize=(5, 3))
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(side=tk.RIGHT, padx=20, pady=20)

root.mainloop()
