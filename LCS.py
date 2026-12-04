def LCS(X, Y):
    m = len(X)
    n = len(Y)

    dp = [[None] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        for j in range(n + 1):
            if i == 0 or j == 0:    # 문자열이 비어있으면 공통 부분 수열 길이는 0
                dp[i][j] = 0
            elif X[i - 1] == Y[j - 1]:  # 마지막 문자가 같으면
                dp[i][j] = dp[i - 1][j - 1] + 1 # 공통 부분 수열 길이는 이전 문자열의 공통 부분 수열 길이에 1을 더한 값
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # --- 여기서부터 역추적해서 LCS 문자열 복원 ---
    index = dp[m][n]
    lcs = [""] * (index + 1)
    lcs[index] = ""

    i, j = m, n
    while i > 0 and j > 0:
        if X[i - 1] == Y[j - 1]:
            lcs[index - 1] = X[i - 1]
            i -= 1
            j -= 1
            index -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    lcs_str = "".join(lcs)
    return dp[m][n], lcs_str