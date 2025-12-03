#алгоритм пошуку максимуму
import time

#Кращий випадок
my_list = list(range(100, 0, -1))
max_value = my_list[0]
count = 0

start_time = time.time()

for i in range(len(my_list)):
    count += 1
    if my_list[i] > max_value:
        max_value = my_list[i]
        count += 1

end_time = time.time()

print(count)
print((end_time - start_time) * 1000)


#середній випадок
my_list = list(range(0, 100))

middle = int(len(my_list) / 2)
my_list[middle] = 999

max_value = my_list[0]
count = 0

start_time = time.time()

for i in range(len(my_list)):
    count += 1
    if my_list[i] > max_value:
        max_value = my_list[i]
        count += 1

end_time = time.time()

print(count)
print((end_time - start_time) * 1000)


#Гірший випадок
my_list = list(range(0, 100))
max_value = my_list[0]
count = 0

start_time = time.time()

for i in range(len(my_list)):
    count += 1
    if my_list[i] > max_value:
        max_value = my_list[i]
        count += 1

end_time = time.time()

print(count)
print((end_time - start_time) * 1000)
