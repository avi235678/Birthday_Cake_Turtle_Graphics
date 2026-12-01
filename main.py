import turtle

# Screen setup
screen = turtle.Screen()
screen.bgcolor("#FDFD96")  # Background color (Light Yellow)
t = turtle.Turtle()
t.speed(3)

def draw_rectangle(color, width, height, x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()

# --- Cake Layers ---
# Base Layer (Brown)
draw_rectangle("#8B4513", 300, 40, -150, -100)

# Layer 1 (Dark Pink)
draw_rectangle("#FF1493", 260, 50, -130, -60)

# Layer 2 (Medium Pink)
draw_rectangle("#FF69B4", 220, 50, -110, -10)

# Layer 3 (Light Pink)
draw_rectangle("#FFB6C1", 180, 50, -90, 40)

# --- Candles ---
colors = ["red", "orange", "yellow", "green", "cyan", "blue", "purple", "magenta", "gray", "gold"]
start_x = -80
for i in range(10):
    # Candle body
    draw_rectangle(colors[i], 10, 40, start_x + (i * 15), 90)

    # Candle flame (Triangle)
    t.penup()
    t.goto(start_x + (i * 15), 130)
    t.pendown()
    t.fillcolor("orange")
    t.begin_fill()
    for _ in range(3):
        t.forward(10)
        t.left(120)
    t.end_fill()

# --- Fireworks/Decorative Sparks ---
def draw_spark(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color("#4B2312")
    for _ in range(18):
        t.forward(40)
        t.backward(40)
        t.right(20)

draw_spark(-180, 150)  # Left Spark
draw_spark(180, 150)  # Right Spark

t.penup()
t.goto(-0, 180)
t.pendown()
t.color("Black")
t.write("Happy Birthday Dear Bestie 🎂", align="center", font=("Arial", 16, "bold"))

t.hideturtle()
turtle.done()