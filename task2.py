import turtle


def koch_curve(t, order, length):
    if order == 0:
        t.forward(length)
        return

    # Рекурсивно малюємо чотири відрізки з
    #  поворотами для створення сніжинки Коха
    koch_curve(t, order - 1, length / 3)
    t.left(60)
    koch_curve(t, order - 1, length / 3)
    t.right(120)
    koch_curve(t, order - 1, length / 3)
    t.left(60)
    koch_curve(t, order - 1, length / 3)


def koch_snow(t, order, length):
    """Малює повну сніжинку Коха з трьох сторін."""
    colors = ['red', 'green', 'blue']
    for i in range(3):
        t.pencolor(colors[i % len(colors)])
        koch_curve(t, order, length)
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
