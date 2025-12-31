def square_area(a):
    c = a **2
    return c

# n= 5
#
# square = square_area(n)
# print(square)


def rectangle_area(a, b):
    c = a * b
    return c

# a = 5
# b = 6
#
# rectangle = rectangle_area(a, b)
#
# print(rectangle)

def circle_area(r):

    c = 3.14 * (r **2)
    return c

# r = 5
#
# circle = circle_area(r)
# print(circle)

user_input = int(input("Что вы хотите выбрать! 1- квадрат, 2- прямоугольник, 3- круг\n >>>" ))

if user_input == 1:
    side = float(input("Введите сторону квадрата >>  "))
    print(square_area(side))
elif user_input == 2:
    side1 = float(input("Введите сторону a прямоугольника >>  "))
    side2 = float("Введите сторону b прямоугольника >>  ")
    print(rectangle_area(side1, side2))
elif user_input == 3:
    r = float(input("Введите сторону радис круга >>  "))
    print(circle_area(r))

