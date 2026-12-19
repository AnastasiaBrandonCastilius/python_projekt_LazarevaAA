#Дан список A размера N и целое число K (1 < K < 4, K < N ). 
#Осуществить циклический сдвиг элементов списка вправо 
#на K позиций (при этом A1 перейдет в AK+1, A2 — в AK+2, ..., AN — в AK). 
#Допускается использовать вспомогательный список из 4 элементов.

import random

def cyclic_shift_right(a, k):
    n = len(a)
    temp = [0] * 4          #вспомогательный список из 4 элементов
    #Сохраняем последние k элементов во вспомогательный список
    for i in range(k):
        temp[i] = a[n - k + i]
    #Сдвигаем первые n-k элементов вправо на k позиций
    for i in range(n - 1, k - 1, -1):
        a[i] = a[i - k]
    #Помещаем сохранённые элементы в начало списка
    for i in range(k):
        a[i] = temp[i]
    return a

#Ввод данных
n = input("Введи размер списка N: ")
while type(n) !=int:
    try:
        n = int(n)
    except ValueError:
        print("Неправильно ввели!")
        n = input("Ввести ЦЕЛОЕ ЧИСЛО: ")
k = input("Введи K (1 < K < 4, K < N): ")
while type(k) !=int:
    try:
        k = int(k)
    except ValueError:
        print("Неправильно ввели!")
        k = input("Ввести ЦЕЛОЕ ЧИСЛО: ")

#Проверка корректности K
while not (1 < k < 4 and k < n):
    print("Ошибка: K должно быть 1 < K < 4 и K < N")
    k = int(input("Пожалуйста введите значение заново: "))

a = [random.randint(1, 100) for _ in range(n)]
print("Исходный список A: ", a)
print("K = ", k)

cyclic_shift_right(a, k)
print("Список после циклического сдвига вправо на ", k, " позиций: ")
print(a)
