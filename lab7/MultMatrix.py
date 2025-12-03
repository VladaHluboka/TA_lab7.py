#множення матриць
import time
def mult_matrix(matrix1, matrix2):
    if len(matrix1[0]) != len(matrix2):
        print('Неможливо помножити матриці')
        return None

    rows1 = len(matrix1)
    cols2 = len(matrix2[0])
    common_len = len(matrix2)

    result_matrix = [[0 for _ in range(cols2)] for _ in range(rows1)]
    for i in range(rows1):
        for j in range(cols2):
            for k in range(common_len):
                result_matrix[i][j] += matrix1[i][k] * matrix2[k][j]

    return result_matrix

n = 100
matrix_1 = [[2 for _ in range(n)] for _ in range(n)]
matrix_2 = [[1 for _ in range(n)] for _ in range(n)]

start_time = time.time()

mult_matrix(matrix_1, matrix_2)

end_time = time.time()
print((end_time - start_time) * 1000)
