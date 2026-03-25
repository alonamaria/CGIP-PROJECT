import tkinter as tk

# Create window
root = tk.Tk()
root.title("Crane Load Lifting - DDA with Translation")

canvas_width = 800
canvas_height = 600
canvas = tk.Canvas(root, width=canvas_width, height=canvas_height, bg="lightblue")
canvas.pack()

# -----------------------------
# DDA Line Drawing Algorithm
# -----------------------------
def draw_line_dda(x1, y1, x2, y2, color):
    dx = x2 - x1
    dy = y2 - y1

    steps = int(max(abs(dx), abs(dy)))

    if steps == 0:
        canvas.create_rectangle(x1, y1, x1+1, y1+1, outline=color)
        return

    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    for i in range(steps):
        canvas.create_rectangle(round(x), round(y),
                                round(x)+1, round(y)+1,
                                outline=color)
        x += x_inc
        y += y_inc

# -----------------------------
# 2D Translation
# -----------------------------
def translate(points, tx, ty):
    new_points = []
    for (x, y) in points:
        new_points.append((x + tx, y + ty))
    return new_points

# -----------------------------
# Draw Crane
# -----------------------------
def draw_crane():
    # Tower (Gray)
    draw_line_dda(200, 500, 200, 200, "gray")
    draw_line_dda(200, 500, 250, 500, "gray")
    draw_line_dda(250, 500, 250, 200, "gray")
    draw_line_dda(200, 200, 250, 200, "gray")

    # Arm (Dark Blue)
    draw_line_dda(225, 200, 550, 200, "darkblue")

    # Support (Red) - shifted start point to avoid touching tower
    draw_line_dda(255, 300, 400, 200, "red")

# -----------------------------
# Draw Load
# -----------------------------
def draw_load(points):
    for i in range(len(points)):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % len(points)]
        draw_line_dda(x1, y1, x2, y2, "brown")

# Initial load coordinates (centered under rope at x=550)
load = [
    (530, 450),
    (570, 450),
    (570, 500),
    (530, 500)
]

lift = 0

# -----------------------------
# Animation Function
# -----------------------------
def animate():
    global lift
    canvas.delete("all")

    # Ground
    canvas.create_rectangle(0, 500, 800, 600, fill="green", outline="green")

    draw_crane()

    # Rope (Black) at x=550
    draw_line_dda(550, 200, 550, 450 - lift, "black")

    # Apply Translation (move load upward)
    lifted_load = translate(load, 0, -lift)
    draw_load(lifted_load)

    # Slow lifting speed
    if lift < 200:
        lift += 1      # smaller step = slower lift
        root.after(60, animate)  # delay for animation speed

# Start animation
animate()

root.mainloop()
