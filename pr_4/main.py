import matplotlib.pyplot as plt
from point_8 import Point_8


#ЗАВДАННЯ 2 (варіант 13)
#створити 3 точки
points = [
    Point_8(10, 10),
    Point_8(30, 25),
    Point_8(-20, -10)
]


#відстань між першою і другою точкою
distance = points[0].distance_to(points[1])
print("Distance between point 1 and point 2:", distance)


#ВІЗУАЛІЗАЦІЯ ДО ЗМІН
x_before = [p.x for p in points]
y_before = [p.y for p in points]

plt.scatter(x_before, y_before)
plt.title("Points BEFORE movement")
plt.grid()
plt.show()


#зсув третьої точки на 40 вгору
points[2].move(0, 40)


#ВІЗУАЛІЗАЦІЯ ПІСЛЯ ЗМІН
x_after = [p.x for p in points]
y_after = [p.y for p in points]

plt.scatter(x_after, y_after)
plt.title("Points AFTER movement")
plt.grid()
plt.show()


#ЗАВДАННЯ 4: ЗАПИС У ФАЙЛ
#варіант 8 - парний
with open("points.txt", "w", encoding="utf-8") as file:
    for i, p in enumerate(points, start=1):
        file.write(f"({i}) {p.x}: {p.y}\n")

#кількість створених об'єктів
print("Total points:", Point_8.get_count())
