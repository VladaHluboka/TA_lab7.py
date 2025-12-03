#алгоритм лінійного пошуку
import time

#Кращий випадок
my_list = list(range(0, 100))
value = my_list[0]
count = 0
start_time = time.time()
for i in range (len(my_list)):
    count += 1
    if my_list[i] == value:
        break

end_time = time.time()
print(count)
print((end_time - start_time) * 1000)


#середній випадок
my_list = list(range(0, 100))

middle = int(len(my_list) / 2)
my_list[middle] = 999

value = 999
count = 0
start_time = time.time()
for i in range (len(my_list)):
    count += 1
    if my_list[i] == value:
        break

end_time = time.time()
print(count)
print((end_time - start_time) * 1000)


#Гірший випадок
my_list = list(range(100, 0, -1))
value = 1
count = 0
start_time = time.time()
for i in range (len(my_list)):
    count += 1
    if my_list[i] == value:
        break

end_time = time.time()
print(count)
print((end_time - start_time) * 1000)
