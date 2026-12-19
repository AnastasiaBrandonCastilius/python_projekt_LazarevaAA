# Задача 1. Вывод элементов списка в заданном порядке:
# A1, A2, AN, A(N-1), A3, A4, A(N-2), A(N-3), ...

import random

def print_special_order(a):
    """Выводит элементы списка в порядке: A1, A2, AN, A(N-1), A3, A4, ..."""
    n = len(a)
    left = 0          # индекс для элементов с начала (A1, A2, A3, ...)
    right = n - 1     # индекс для элементов с конца (AN, A(N-1), ...)
    result = []

    while left <= right:
        # Берём по два элемента с начала
        for _ in range(2):
            if left <= right:
                result.append(a[left])
                left += 1
        # Берём по два элемента с конца
        for _ in range(2):
            if left <= right:
                result.append(a[right])
                right -= 1

    print("Исходный список A:", a)
    print("Элементы в требуемом порядке:", result)
    return result


# Ввод размера списка
n = int(input("Введи размер списка N: "))
a = [random.randint(1, 100) for _ in range(n)]
print_special_order(a)
