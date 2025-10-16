import tkinter as tk
import time
import math

# Ventana principal
root = tk.Tk()
root.title("Analog Clock with Python")
root.resizable(False, False)
root.configure(bg="#0d1117")  

canvas = tk.Canvas(root, width=320, height=320, bg="#0d1117", highlightthickness=0)
canvas.pack(pady=15)

# --- Texto del reloj digital ---
label_time = tk.Label(root, font=("Consolas", 20, "bold"), fg="#00ffcc", bg="#0d1117")
label_time.pack()

# --- Texto con la fecha ---
label_date = tk.Label(root, font=("Consolas", 12), fg="#58a6ff", bg="#0d1117")
label_date.pack()

# Función para dibujar el reloj
def draw_clock():
    canvas.delete("all")

    # Dibujar círculo del reloj (con sombra ligera)
    canvas.create_oval(25, 25, 295, 295, outline="#30363d", width=6)
    canvas.create_oval(30, 30, 290, 290, outline="#00ffcc", width=3)

    # Dibujar marcas de las horas 
    for i in range(12):
        angle = math.radians(i * 30)
        x1 = 160 + 105 * math.sin(angle)
        y1 = 160 - 105 * math.cos(angle)
        x2 = 160 + 130 * math.sin(angle)
        y2 = 160 - 130 * math.cos(angle)
        canvas.create_line(x1, y1, x2, y2, fill="#00ffcc", width=2)

        # Dibujar números
        num_x = 160 + 90 * math.sin(angle)
        num_y = 160 - 90 * math.cos(angle)
        canvas.create_text(num_x, num_y, text=str(i if i != 0 else 12), fill="white", font=("Consolas", 10, "bold"))

    # Obtener hora actual
    now = time.localtime()
    h, m, s = now.tm_hour % 12, now.tm_min, now.tm_sec

    # Calcular ángulos de las manecillas
    angle_h = math.radians((h + m / 60) * 30)
    angle_m = math.radians(m * 6)
    angle_s = math.radians(s * 6)

    # Dibujar manecilla de la hora
    xh = 160 + 60 * math.sin(angle_h)
    yh = 160 - 60 * math.cos(angle_h)
    canvas.create_line(160, 160, xh, yh, fill="#f0f6fc", width=6, capstyle=tk.ROUND)

    # Dibujar manecilla del minuto
    xm = 160 + 85 * math.sin(angle_m)
    ym = 160 - 85 * math.cos(angle_m)
    canvas.create_line(160, 160, xm, ym, fill="#00ffcc", width=4, capstyle=tk.ROUND)

    # Dibujar manecilla del segundo (más delgada y luminosa)
    xs = 160 + 100 * math.sin(angle_s)
    ys = 160 - 100 * math.cos(angle_s)
    canvas.create_line(160, 160, xs, ys, fill="#ff0055", width=2, capstyle=tk.ROUND)

    # Dibujar centro
    canvas.create_oval(155, 155, 165, 165, fill="#00ffcc", outline="")

    # Actualizar reloj digital
    label_time.config(text=time.strftime("%H:%M:%S"))
    label_date.config(text=time.strftime("%A, %d %B %Y"))

    # Redibujar cada segundo
    root.after(1000, draw_clock)

# Iniciar animación
draw_clock()
root.mainloop()
