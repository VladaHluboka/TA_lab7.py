#Швидке сортування
import time

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return quicksort(left) + middle + quicksort(right)


#Кращий випадок
my_list = list(range(0, 20))

start_time = time.time()
sorted_list = quicksort(my_list)
end_time = time.time()

print((end_time - start_time) * 1000)


#середній випадок
my_list = [2, 56, 7, 12, 6, 90, 1, -6, 78, 60, 11, 45, 9, 0, 122, 50, 19, 20]

start_time = time.time()
sorted_list_mid = quicksort(my_list)
end_time = time.time()

print((end_time - start_time) * 1000)


#Гірший випадок
my_list = list(range(20, 0, -1))

start_time = time.time()
sorted_list_slow = quicksort(my_list)
end_time = time.time()

print((end_time - start_time) * 1000)

