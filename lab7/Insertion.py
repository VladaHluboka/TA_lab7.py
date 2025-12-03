#Сортування вставками
import time

#Кращий випадок
my_list = list(range(0, 20))

start_time = time.time()

for i in range(1, len(my_list)):
    key = my_list[i]
    j = i - 1
    while j >= 0 and key < my_list[j]:
        my_list[j + 1] = my_list[j]
        j -= 1
    my_list[j + 1] = key

end_time = time.time()

print((end_time - start_time) * 1000)


#середній випадок
my_list = [2, 56, 7, 12, 6, 90, 1, -6, 78, 60, 11, 45, 9, 0, 122, 50, 19, 20]

start_time = time.time()

for i in range(1, len(my_list)):
    key = my_list[i]
    j = i - 1
    while j >= 0 and key < my_list[j]:
        my_list[j + 1] = my_list[j]
        j -= 1
    my_list[j + 1] = key

end_time = time.time()

print((end_time - start_time) * 1000)


#Гірший випадок
my_list = list(range(20, 0, -1))

start_time = time.time()

for i in range(1, len(my_list)):
    key = my_list[i]
    j = i - 1
    while j >= 0 and key < my_list[j]:
        my_list[j + 1] = my_list[j]
        j -= 1
    my_list[j + 1] = key

end_time = time.time()

print((end_time - start_time) * 1000)

