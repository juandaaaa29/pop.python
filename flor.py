import turtle
import math

# Configuración inicial
screen = turtle.Screen()
screen.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
turtle.colormode(255)  # Para colores RGB

# Función para crear una “pétala” usando senos y cosenos
def petal(k, scale=20):
    x = scale * math.sin(k) * math.cos(k)
    y = scale * math.sin(k)
    return x, y

# Dibujar la flor
colors = [(255, 0, 0), (255, 192, 203), (255, 165, 0), (255, 255, 0), (0, 255, 0)]

t.penup()
for i in range(0, 360, 5):  # Rotación de pétalas
    t.goto(0, 0)
    t.pendown()
    t.color(colors[i % len(colors)])
    for j in range(0, 100):  # Dibujar pétala
        k = math.radians(j*3.6)
        x, y = petal(k)
        t.goto(x * math.cos(math.radians(i)) - y * math.sin(math.radians(i)),
               x * math.sin(math.radians(i)) + y * math.cos(math.radians(i)))
    t.penup()

t.hideturtle()
turtle.done()