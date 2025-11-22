import sys


def move_disc(src, dest):
    disk = khanoi[src].pop()
    khanoi[dest].append(disk)
    print(f"Перемістити диск {disk} з {src} до {dest}")
    print(f"Проміжний стан: {khanoi}")


def solve_khanoi(n, first, second, third):
    if n == 0:
        return
    if n == 1:
        move_disc(first, third)
        return

    solve_khanoi(n-1, first, third, second)
    move_disc(first, third)
    solve_khanoi(n-1, second, first, third)


try:
    n_disks = int(input("Введіть кількість дисків:"))
except ValueError:
    print('Можна вводити тільки цілі числа')
    sys.exit(1)

khanoi = {
    "A": list(range(n_disks, 0, -1)),
    "B": [],
    "C": []
}

print(f"Початковий стан {khanoi}")
solve_khanoi(n_disks, "A", "B", "C")
print(f"Кінцевий стан {khanoi}")
