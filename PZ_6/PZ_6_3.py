#Дан список A размера N и целое число K (1 < K < 4, K < N ). 
#Осуществить циклический сдвиг элементов списка вправо на K позиций 
#(при этом A1 перейдет в AK+1, A2 — в AK+2, ..., AN — в AK). 
#Допускается использовать вспомогательный список из 4 элементов.
 
def shift_right(a, k):
    n = len(a)
    k = k % n  #на случай, если k >= n
    return a[-k:] + a[:-k] if k else a[:]
 
# Ввод данных
n = input("Введите N: ")
while type(n) !=int:
    try:
        n = int(n)
    except ValueError:
        print("Неправильно ввели!")
        n = input("Ввести ЦЕЛОЕ ЧИСЛО ")
a = []
for i in range(n):
    a.append(int(input(f"A[{i+1}] = ")))
 
k = input("Введите K (1 < K < 4): ")
while type(k) !=int:
    try:
        k = int(k)
    except ValueError:
        print("Неправильно ввели!")
        k = input("Ввести ЦЕЛОЕ ЧИСЛО ")
while not (1 < k < 4 and k < n):
    k = input("Некорректно. Введите K (1 < K < 4, K < N): ")
 
print("Исходный список:", a)
result = shift_right(a, k)
print(f"После сдвига вправо на {k}:", result)
