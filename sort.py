import random  #импортим модуль random

#создаем 2 списка
a = random.sample(range(1000000), 100)
b = random.sample(range(1000000), 100)

#переменные
d = []
max_i = 0
k1 = 0  #счётчик выбора
k2 = 0  #счётчик пузырька



print("сортировка выборкой") #сортируем выбором
for i in range(100):
    max_i = 0
    for j in range(100 - i):
        if b[j] > b[max_i]:
            max_i = j
        k1 += 1
    d.append(b[max_i])
    b.pop(max_i)
    print(d)

print("сортировка пузырьком") #сортировка пузырём
for i in range(100):
    for j in range(99):
          if a[j] < a[j+1]:
            a[j], a[j+1] = a[j+1], a[j] 
            print(a)   

            k2 += 1
      
      
print() #выводим количества сравнений
print(k1, k2)

 