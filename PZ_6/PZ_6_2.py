#Дан целочисленный список размера N, содержащий ровно два одинаковых элемента.
#Найти номера одинаковых элементов и вывести эти номера в порядке возрастания.
def find_duplicates(a):
    seen = {}  # значение -> индекс первого вхождения
    for i, value in enumerate(a):
        if value in seen:
            return seen[value], i   # нашли пару
        seen[value] = i
    return None  # не должно случиться по условию
 
# Ввод данных
n = input("Введите N: ")
#проверка
while type(n) !=int:
    try:
        n = int(n)
    except ValueError:
        print("Неправильно ввели!")
        n = input("Ввести ЦЕЛОЕ ЧИСЛО ")
a = []
for i in range(n):
    a.append(int(input(f"A[{i+1}] = ")))
 
print("Исходный список:", a)
 
result = find_duplicates(a)
if result is not None:
    i, j = result
    # приводим к «человеческим» номерам (с 1)
    print(f"Одинаковые элементы: {a[i]} и {a[j]}")
    print(f"Их номера (в порядке возрастания): {i + 1} и {j + 1}")
else:
    print("Одинаковых элементов не найдено")
