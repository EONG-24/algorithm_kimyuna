def matrix_chain(p: list[int]) -> tuple[int, list[list[int]]]:
    """
    p: 길이 n + 1인 차원 리스트
       행렬 A_i (1 <= i <= n)의 크기는 p[i-1] x p[i]
    반환값:
       (A_1 ~ A_n 최소 곱셈 횟수 m[1][n], DP 테이블 m)
    """
    # 곱하려는 행렬 개수 n, 무한대 inf
    n = len(p) - 1
    inf = float("inf")

    # (n + 1) x (n + 1) 테이블 생성 (1-based 인덱스 사용)
    m = [[0] * (n + 1) for _ in range(n + 1)]

    # 1. 길이가 0인 구간(자기 자신만 있는 경우, i == j): 곱셈 횟수 0
    for i in range(1, n + 1):
        m[i][i] = 0

    # 2. r: 구간 길이 차이 (j - i). 1부터 n - 1까지 늘려감
    for r in range(1, n):
        # i: 구간 시작 행렬 번호 (1부터 n - r까지), j: 구간 끝 행렬 번호 (i + r)
        for i in range(1, n - r + 1):
            j = i + r  # j: 구간 끝 행렬 번호
            m[i][j] = inf

            # k: (A_i ... A_k) 와 (A_{k+1} ... A_j)로 나누는 분할점
            for k in range(i, j):
                cost = m[i][k] + m[k + 1][j] + p[i - 1] * p[k] * p[j]
                if cost < m[i][j]:
                    m[i][j] = cost

    return m[1][n], m


# --- 실행 예시 ---
# 행렬 3개: A1(10x20), A2(20x30), A3(30x40) -> n = 3, p = [10, 20, 30, 40]
p = [10, 20, 30, 40]
q = [4, 5, 9, 8, 10, 100, 5]
min_ops1, dp_table1 = matrix_chain(p)
min_ops2, dp_table2 = matrix_chain(q)

print("최소 스칼라 곱셈 횟수 m[1][n]:", min_ops1)
print("\nDP 테이블 m (1~n 행/열):")
for row in dp_table1[1:]:
    print(row[1:])


print("\n최소 스칼라 곱셈 횟수 m[1][n]:", min_ops2)
print("\nDP 테이블 m (1~n 행/열):")
for row in dp_table2[1:]:
    print(row[1:])
