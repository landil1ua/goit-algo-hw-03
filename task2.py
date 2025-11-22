import turtle


def koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, order - 1, size / 3)
            t.left(angle)


def koch_snow(t, length, level):
    colors = ['red', 'green', 'blue']
    """Малює повну сніжинку Коха з трьох сторін."""
    for i in range(3):
        t.pencolor(colors[i])
        koch_curve(t, length, level)
        t.right(120)


def draw_koch_show(order, size=300):
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.hideturtle()
    turtle.tracer(0, 0)
    t.speed(0)
    t.penup()
    t.goto(-size / 2, 0)
    t.pendown()

    koch_snow(t, order, size)

    turtle.update()

    window.mainloop()


# Виклик функції
if __name__ == "__main__":
    level = int(input("Введіть рівень рекурсії (0–6): "))
    draw_koch_show(level, 300)
