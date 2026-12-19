#Дан целочисленный список размера N, содержащий ровно два одинаковых элемента. 
#Найти номера одинаковых элементов и вывести эти номера в порядке возрастания.

import random

def find_duplicates(a):
    seen = {}          #значение -> первый индекс (1-based)
    duplicates = []    #индексы повторяющихся элементов

    for i, value in enumerate(a, start=1):
        if value in seen:
            duplicates.append(seen[value])
            duplicates.append(i)
        else:
            seen[value] = i

    duplicates.sort()
    return duplicates


#ввод размера списка
n = input("Введите размер списка больше единицы: ")
while type(n) !=int:
    try:
        n = int(n)
    except ValueError:
        print("Неправильно ввели!")
        n = input("Ввести ЦЕЛОЕ ЧИСЛО: ")
while n <= 1:
    n = int(input("Неправильно! Введите размер списка больше единицы: "))

#генерация списка с двумя одинаковыми элементами
a = random.sample(range(1, 100), n - 1)   #n-1 уникальных чисел
dup_value = random.choice(a)              #выбираем одно из них для дублирования
a.append(dup_value)                       #добавляем дубликат
random.shuffle(a)                         #перемешиваем

print("Исходный список A: ", a)

duplicates = find_duplicates(a)
if len(duplicates) == 2:
    print("Номера одинаковых элементов (в порядке возрастания): ", duplicates)
else:
    print("Ошибка: найдено", len(duplicates), "одинаковых элементов")
