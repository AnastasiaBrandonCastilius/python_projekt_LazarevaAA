#Описать функцию Power1(A, B) вещественного типа, находящую величину AB по формуле
#AB = exp(B*ln(A)) (параметры A и B — вещественные). В случае нулевого или отрицательного
#параметра A функция возвращает 0. С помощью этой функции найти степени AP, BP, CP,
#если даны числа P, A, B, C.
#создаём функцию
import math
def power1(a, b):
    if a <= 0:
        return 0.0
    return math.exp(b * math.log(a))
 
# Ввод данных
p = input("Введите P: ")
a = input("Введите A: ")
b = input("Введите B: ")
c = input("Введите C: ")
 
#проверка чисел
while type(p) !=float:
    try:
        p = float(p)
    except ValueError:
        print("Неправильно ввели!")
        p = input("Ввести ЧИСЛО ")
while type(a) !=float:
    try:
        a = float(a)
    except ValueError:
        print("Неправильно ввели!")
        a = input("Ввести ЧИСЛО ")
while type(b) !=float:
    try:
        b = float(b)
    except ValueError:
        print("Неправильно ввели!")
        b = input("Ввести ЧИСЛО ")
while type(c) !=float:
    try:
        c = float(c)
    except ValueError:
        print("Неправильно ввели!")
        c = input("Ввести ЧИСЛО ")
 
# Вычисление степеней
ap = power1(a, p)
bp = power1(b, p)
cp = power1(c, p)
 
print(f"A^P = {a}^{p} = {ap}")
print(f"B^P = {b}^{p} = {bp}")
print(f"C^P = {c}^{p} = {cp}")
