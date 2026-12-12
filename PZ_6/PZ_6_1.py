#Дан список A размера N. Вывести его элементы в следующем порядке: A1, A2, AN,
# AN-1, A3, A4, AN-2, AN-3, … .
#создаём функцию
def print_order(a):
    n = len(a)
    #индекс начала
    left = 0          
     #индекс конца
    right = n - 1    
    take_from_left = True
 
    result = []
    while left <= right:
        if take_from_left:
            #берём до двух элементов с начала
            for _ in range(2):
                if left <= right:
                    result.append(a[left])
                    left += 1
        else:
            #берём до двух элементов с конца
            for _ in range(2):
                if left <= right:
                    result.append(a[right])
                    right -= 1
        #меняем сторону
        take_from_left = not take_from_left  
 
    return result
 
# Ввод данных
n = (input("Введите N: "))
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
print("Результат:", print_order(a))
