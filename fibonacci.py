# ---------- 1) O(2^n): 단순 재귀 ----------
def fib_rec(n):
    if n < 2:
        return n
    return fib_rec(n-1) + fib_rec(n-2)

# ---------- 2) O(n): DP (bottom-up) ----------
def fib_dp(n):
    if n < 2:
        return n
    a, b = 0, 1
    for _ in range(n-1):
        a, b = b, a + b
    return b

# ---------- 3) O(log n): 행렬 거듭제곱 ----------
def mat_mul(A, B):
    return [[A[0][0]*B[0][0]+A[0][1]*B[1][0], A[0][0]*B[0][1]+A[0][1]*B[1][1]],
            [A[1][0]*B[0][0]+A[1][1]*B[1][0], A[1][0]*B[0][1]+A[1][1]*B[1][1]]]

def fib_log(n):
    result = [[1, 0], [0, 1]]   # 단위행렬
    base = [[1, 1], [1, 0]]
    while n > 0:
        if n & 1:               # n의 현재 비트가 1이면 곱함
            result = mat_mul(result, base)
        base = mat_mul(base, base)   # 제곱
        n >>= 1
    return result[0][1]

# ---------- 확인 ----------
print([fib_rec(i) for i in range(10)])
print([fib_dp(i) for i in range(10)])
print([fib_log(i) for i in range(10)])
print(all(fib_rec(i) == fib_dp(i) == fib_log(i) for i in range(25)), fib_dp(90) == fib_log(90))
