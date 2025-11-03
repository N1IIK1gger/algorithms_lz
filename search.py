import random  #импортим модуль
a = sorted(random.sample(range(1000000), 100)) #сортированный список
k1, k2= 0, 0  #счётчик сравнений
 
b = a.copy() # Создаем копию массива 1
print(a) #Выводим исходный массив
element = int(input('Введите число, которое вы хотите найти')) # Спрашиваем нужный элемент для поиска



# Цикл линейного поиска элемента
for i in range(len(a)):
    if a[i] == element:
        print(f"Индекс элемента: {i}")
        break
    else:
        k1 += 1
        if k1 == len(a):
            print('Элемент не найден')
print(f'Количество сравнений по линейному поиску: {k1}') # выводим



first = 0 #для сравнения переменная
last = len(b) - 1 # Последний индекс
index = -1 #Просто индекс

#цикл сравнения методом бинарного поиска
while (first <= last) and (index == -1):
    mid = (first+last)//2
    if b[mid] == element:
        print(f"Индекс элемента: {mid}")
        break
    else:
        k2 += 1
        if k2 == len(b):
            print('Элемент не найден')
        elif element < b[mid]:
            last = mid -1
        else:
            first = mid +1
print(f'Количество сравнений по бинарному поиску: {k2}') # выводим