import sys
input = sys.stdin.readline

n, m = map(int, input().split())
data = []

for i in range(n):
    a = list(map(int, input().split()))
    data.append(a)

dp = [[0]*(n+1) for i in range(n+1)]

for i in range(1, n+1):
    for j in range(1, n+1):
        dp[i][j] = dp[i][j-1] + dp[i-1][j] - dp[i-1][j-1] + data[i-1][j-1]