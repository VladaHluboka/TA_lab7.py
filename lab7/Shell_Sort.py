#Сортування Шела
import time

#Кращий випадок
my_list = list(range(0, 20))
n = len(my_list)

start_time = time.time()

gap = n // 2
while gap > 0:
    for i in range(gap, n):
        temp = my_list[i]
        j = i
        while j >= gap and my_list[j - gap] > temp:
            my_list[j] = my_list[j - gap]
            j -= gap
        my_list[j] = temp
    gap //= 2

end_time = time.time()

print((end_time - start_time) * 1000)


#середній випадок
my_list = [2, 56, 7, 12, 6, 90, 1, -6, 78, 60, 11, 45, 9, 0, 122, 50, 19, 20]
n = len(my_list)

start_time = time.time()

gap = n // 2
while gap > 0:
    for i in range(gap, n):
        temp = my_list[i]
        j = i
        while j >= gap and my_list[j - gap] > temp:
            my_list[j] = my_list[j - gap]
            j -= gap
        my_list[j] = temp
    gap //= 2

end_time = time.time()

print((end_time - start_time) * 1000)


#Гірший випадок
my_list = list(range(20, 0, -1))
n = len(my_list)

start_time = time.time()

gap = n // 2
while gap > 0:
    for i in range(gap, n):
        temp = my_list[i]
        j = i
        while j >= gap and my_list[j - gap] > temp:
            my_list[j] = my_list[j - gap]
            j -= gap
        my_list[j] = temp
    gap //= 2

end_time = time.time()

print((end_time - start_time) * 1000)

