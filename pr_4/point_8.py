import math


class Point_8:
    """
    Клас Point_8 описує точку на площині з координатами (x, y)
    """

    __count = 0  #змінна класу - кількість створених об'єктів

    def __init__(self, x=0.0, y=0.0):
        self.x = x
        self.y = y
        Point_8.__count += 1

    def __del__(self):
        Point_8.__count -= 1
        print("Point_8 object destroyed")


    #ГЕТТЕРИ ТА СЕТТЕРИ
    @property
    def x(self):
        return self.__x

    @x.setter
    def x(self, value):
        if -100 <= value <= 100:
            self.__x = value
        else:
            self.__x = 0

    @property
    def y(self):
        return self.__y

    @y.setter
    def y(self, value):
        if -100 <= value <= 100:
            self.__y = value
        else:
            self.__y = 0


    #МЕТОДИ КЛАСУ
    def move(self, dx, dy):
        """Зсув точки по x та y"""
        self.x += dx
        self.y += dy

    def distance_to(self, other):
        """Обчислення відстані до іншої точки"""
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

    @classmethod
    def get_count(cls):
        """Повертає кількість створених об'єктів"""
        return cls.__count
