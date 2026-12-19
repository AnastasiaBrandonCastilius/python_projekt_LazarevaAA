#Дана строка. Преобразовать в ней все прописные латинские буквы в строчные.
#Создаю функцию
def to_lower_latin(s):
    result = []
    for ch in s:
        # Проверяем, что символ — прописная латинская буква (A-Z)
        if 'A' <= ch <= 'Z':
            result.append(ch.lower())
        else:
            result.append(ch)
    return ''.join(result)

#ввод строки
source = input("Введите строку из латинских букв: ")
while 'а' <= source <= 'я' or 'А' <= source <= 'Я':
    source = input("Введите строку на латинском: ")

print("Исходная строка: ", source)
print("Преобразованная строка: ", to_lower_latin(source))
