import tkinter as tk
import math

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None
class DoublyCircularList:
    def __init__(self):
        self.head = None
        self.current = None

    def add(self, value):
        new = Node(value)
        if not self.head:
            self.head = new
            new.next = new
            new.prev = new
        else:
            tail = self.head.prev
            tail.next = new
            new.prev = tail
            new.next = self.head
            self.head.prev = new

    def advance(self):
        # Avanza al siguiente nodo
        if not self.current:
            self.current = self.head
        else:
            self.current = self.current.next
        return self.current.value

    def get_value(self):
        # Devuelve el valor actual
        if not self.current:
            self.current = self.head
        return self.current.value

# Crear listas circulares para hora, minuto y segundo
hours = DoublyCircularList()
minutes = DoublyCircularList()
seconds = DoublyCircularList()

for i in range(1, 13):
    hours.add(i)
for i in range(60):
    minutes.add(i)
    seconds.add(i)

# Inicializar valores actuales
hours.current = hours.head
minutes.current = minutes.head
seconds.current = seconds.head

root = tk.Tk()
root.title("Reloj Analogico")
root.resizable(False, False)
root.configure(bg="#0d1117")

canvas = tk.Canvas(root, width=320, height=320, bg="#0d1117", highlightthickness=0)
canvas.pack(pady=15)

label_time = tk.Label(root, font=("Consolas", 18, "bold"), fg="#00ffcc", bg="#0d1117")
label_time.pack()


def draw_clock():
    canvas.delete("all")

    # Dibujar bordes del reloj
    canvas.create_oval(25, 25, 295, 295, outline="#30363d", width=6)
    canvas.create_oval(30, 30, 290, 290, outline="#00ffcc", width=3)

    # Dibujar marcas de hora
    for i in range(12):
        angle = math.radians(i * 30)
        x1 = 160 + 110 * math.sin(angle)
        y1 = 160 - 110 * math.cos(angle)
        x2 = 160 + 130 * math.sin(angle)
        y2 = 160 - 130 * math.cos(angle)
        canvas.create_line(x1, y1, x2, y2, fill="#00ffcc", width=2)

    # Obtener valores actuales de las listas
    h = hours.get_value()
    m = minutes.get_value()
    s = seconds.get_value()

    # Calcular ángulos
    angle_h = math.radians((h % 12) * 30 + (m / 60) * 30)
    angle_m = math.radians(m * 6)
    angle_s = math.radians(s * 6)

    # Dibujar manecillas
    # Hora
    xh = 160 + 60 * math.sin(angle_h)
    yh = 160 - 60 * math.cos(angle_h)
    canvas.create_line(160, 160, xh, yh, fill="#f0f6fc", width=6, capstyle=tk.ROUND)

    # Minuto
    xm = 160 + 85 * math.sin(angle_m)
    ym = 160 - 85 * math.cos(angle_m)
    canvas.create_line(160, 160, xm, ym, fill="#00ffcc", width=4, capstyle=tk.ROUND)

    # Segundo
    xs = 160 + 100 * math.sin(angle_s)
    ys = 160 - 100 * math.cos(angle_s)
    canvas.create_line(160, 160, xs, ys, fill="#ff0055", width=2, capstyle=tk.ROUND)

    # Centro
    canvas.create_oval(155, 155, 165, 165, fill="#00ffcc", outline="")

    # Mostrar hora digital simulada
    label_time.config(text=f"{h:02}:{m:02}:{s:02}")

    # Actualizar tiempo (avanzar en las listas)
    s = seconds.advance()
    if s == 0:          
        m = minutes.advance()
        if m == 0:      
            hours.advance()

    # Redibujar cada segundo
    root.after(1000, draw_clock)

# Iniciar animación
draw_clock()
root.mainloop()
