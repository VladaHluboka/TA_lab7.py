#сумування двох матриць
import time
def sum_matrix(matrix1, matrix2):
    if len(matrix1) != len(matrix2):
        print('Неможливо додати матриці')
        return None

    result_matrix = [[0 for _ in range(len(matrix1[0]))] for _ in range(len(matrix1))]
    for i in range(len(matrix1)):
        for j in range(len(matrix1[i])):
            result_matrix[i][j] = matrix1[i][j] + matrix2[i][j]
    return result_matrix

n = 100
matrix_1 = [[2 for _ in range(n)] for _ in range(n)]
matrix_2 = [[1 for _ in range(n)] for _ in range(n)]

start_time = time.time()

sum_matrix(matrix_1, matrix_2)

end_time = time.time()
print((end_time - start_time) * 1000)
