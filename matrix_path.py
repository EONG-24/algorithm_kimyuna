def matrix_path(m):
    n = len(m)
    c = [[0] * n for _ in range(n)]

    c[0][0] = m[0][0]
    for i in range(1, n):                      # 첫 열
        c[i][0] = m[i][0] + c[i-1][0]
    for j in range(1, n):                      # 첫 행
        c[0][j] = m[0][j] + c[0][j-1]

    for i in range(1, n):
        for j in range(1, n):
            c[i][j] = m[i][j] + min(c[i-1][j], c[i][j-1])

    return c


m = [
    [6,  7, 12,  5],
    [5,  3, 11, 18],
    [7, 17,  3,  3],
    [8, 10, 14,  9],
]

c = matrix_path(m)
for row in c:
    print(" ".join(f"{x:3d}" for x in row))
print("최소 비용:", c[-1][-1])
