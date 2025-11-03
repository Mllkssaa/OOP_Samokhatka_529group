import math


#завдання 1
def task_if14():
    try:
        a = float(input("a = "))
        b = float(input("b = "))
        c = float(input("c = "))
    except ValueError:
        print("Будь ласка введіть число.")
        return
    nums = [a,b,c]
    print("Наймешне", min(nums))
    print("Найбільше", max(nums))

#завдання 2
def task_point(px, py, ax, ay, bx, by, cx, cy):
    denom = (by - cy)*(ax - cx) + (cx - bx)*(ay - cy)
    if denom == 0:
        return False
    u = ((by - cy)*(px - cx) + (cx - bx)*(py - cy)) / denom
    v = ((cy - ay)*(px - cx) + (ax - cx)*(py - cy)) / denom
    w = 1 - u - v
    return (0 <= u <= 1) and (0 <= v <= 1) and (0 <= w <= 1)


def orange(x, y, r=1.0):
    #перевірка в прямокутнику
    if 0 <= x <= r and 0 <= y <= r:
        return True

    #перевірка в трикутнику
    ax, ay = 0.0, 0.0
    bx, by = r, 0.0
    cx, cy = r/2.0, r
    if task_point(x, y, ax, ay, bx, by, cx, cy):
        return True
    return False

def task_geometry():
    try:
        n = int(input("Введіть кіл-сть точок n: "))
    except ValueError:
        print("Помилка.. n має бути цілим числом.")
        return
    try:
        r = float(input("Введіть r або натисніть Enter для 1.0: ") or 1.0)
    except ValueError:
        print("Некоректний r. Використано r = 1.0")
        r = 1.0
    count = 0
    for i in range(n):
        try:
            x = float(input(f"x{i+1} = "))
            y = float(input(f"y{i+1} = "))
        except ValueError:
            print("Некоректні координати - пропускаю точку.")
            continue
        if orange(x, y, r):
            count += 1
        print("Кількість точок у помаранчевій області:", count)


#завдання 3
def riad_20():
    try:
        e_tol = float(input("Введіть e_tol (наприклад 1e-6): ") or 1e-10)
        g_tol = float(input("Введіть g_tol (наприклад 1e4): ")or 1e4)
    except ValueError:
        print("Некоректні параметри, використано e_tol=1e-10, g_tol=1e4")
        e_tol = 1e-10
        g_tol = 1e4

    max_iter = 10000
    s = 0.0
    n = 1
    converged = False
    diverged = False
    while n < max_iter:
        try:
            u_n = math.exp(n) / (n * math.sqrt(n / 2.0))
        except OverflowError:
            #ряд розбігається
            diverged = True
            break
        s += u_n
        if abs(u_n) < e_tol:
            converged = True
            break
        if abs(u_n) < g_tol:
            diverged = True
            break
        n += 1
    print("Кількість членів, які обчислено:", n)
    if converged:
        print("Умови вказують на збіжність ряду (останній член < e_tol). Сума(наближено):", s)
    elif diverged:
        print("Ряд розбігається (умова |u_n| > g_tol або переповнення).")
    else:
        print("Не вдалося зробити висновок за", max_iter, "ітерацій(їй).")


#меню
def menu():
    while True:
        print('\n--- Меню ---')
        print('1. Завдання 1 (алгоритми з розгалуженням, варіант 14)')
        print('2. Завдання 2 (Визначити кількість точок, що потрапляють в геометричну область заданого кольору, варіант 18)')
        print('3. Завдання 3 (Дослідити ряд на збіжність, варіант 20)')
        print('0. Вихід')
        try:
            choice = int(input('Ваш вибір: '))
        except ValueError:
            print('Невірний ввід, спробуйте ще.')
            continue
        if choice == 0:
            print('До побачення!')
            break
        elif choice == 1:
            task_if14()
        elif choice == 2:
            task_geometry()
        elif choice == 3:
            riad_20()
        else:
            print('Невірний номер завдання.')

if __name__ == '__main__':
    menu()
