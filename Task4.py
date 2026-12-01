matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

n = len(matrix)

found = False

for i in range(n):
    for j in range(n):
        if matrix[i][j] == min(matrix[i]) and matrix[i][j] == max(matrix[k][j] for k in range(n)):
            print("Седловая точка:", matrix[i][j])
            print("Координаты: строка", i + 1, "столбец", j + 1)
            found = True

if not found:
    print("Седловых точек нет")
