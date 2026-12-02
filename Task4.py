matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

try:
    n = len(matrix)

    if n == 0:
        raise ValueError("Матрица пустая")

    for row in matrix:
        if len(row) != n:
            raise ValueError("Матрица должна быть квадратной")

        for element in row:
            if not isinstance(element, (int, float)):
                raise TypeError("В матрице должны быть только числа")

    found = False

    for i in range(n):
        for j in range(n):
            if matrix[i][j] == min(matrix[i]) and matrix[i][j] == max(matrix[k][j] for k in range(n)):
                print("Седловая точка:", matrix[i][j])
                print("Координаты: строка", i + 1, "столбец", j + 1)
                found = True

    if not found:
        print("Седловых точек нет")

except (ValueError, TypeError) as error:
    print("Ошибка:", error)
