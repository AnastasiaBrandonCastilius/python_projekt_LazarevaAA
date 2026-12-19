#Дан список А размера N. Вывести его элементы в следующем порядке:
#A1, A2, AN, A(N-1), A3, A4, A(N-2), A(N-3), ...

import random

def print_special_order(a):
    n = len(a)
    left = 0          #для элементов с начала
    right = n - 1     #для элементов с конца
    result = []

    while left <= right:
        #берём два числа с начала
        for _ in range(2):
            if left <= right:
                result.append(a[left])
                left += 1
        #берём два числа с конца
        for _ in range(2):
            if left <= right:
                result.append(a[right])
                right -= 1

    print("Исходный список A: ", a)
    print("Элементы в требуемом порядке: ", result)
    return result


#ввод размера списка
n = input("Введи размер списка N: ")
while type(n) !=int:
    try:
        n = int(n)
    except ValueError:
        print("Неправильно ввели!")
        n = input("Ввести ЦЕЛОЕ ЧИСЛО: ")
while n <= 0:
    n = int(input("Неправильно! Введите размер списка больше нуля: "))
a = [random.randint(1, 100) for _ in range(n)]
print_special_order(a)
