#сортування вибором
import time


#Кращий випадок
my_list = list(range(0, 20))
n = len(my_list)

start_time = time.time()

for i in range(n):
    min_index = i
    for j in range(i + 1, n):
        if my_list[j] < my_list[min_index]:
            min_index = j

    my_list[i], my_list[min_index] = my_list[min_index], my_list[i]

end_time = time.time()

print((end_time - start_time) * 1000)


#середній випадок
my_list = [2, 56, 7, 12, 6, 90, 1, -6, 78, 60, 11, 45, 9, 0, 122, 50, 19, 20]
n = len(my_list)

start_time = time.time()

for i in range(n):
    min_index = i
    for j in range(i + 1, n):
        if my_list[j] < my_list[min_index]:
            min_index = j

    my_list[i], my_list[min_index] = my_list[min_index], my_list[i]

end_time = time.time()

print((end_time - start_time) * 1000)


#Гірший випадок
my_list = list(range(20, 0, -1))
n = len(my_list)

start_time = time.time()

for i in range(n):
    min_index = i
    for j in range(i + 1, n):
        if my_list[j] < my_list[min_index]:
            min_index = j

    my_list[i], my_list[min_index] = my_list[min_index], my_list[i]

end_time = time.time()

print((end_time - start_time) * 1000)

