def make_kmp_table(pattern):
    m = len(pattern)
    border = [-1] * (m + 1)
    i = 0
    j = -1

    while i < m:
        while j >= 0 and pattern[i] != pattern[j]:
            j = border[j]

        i += 1
        j += 1
        border[i] = j

    return border


def kmp_search(pattern, border, text):

    m, i = 0, 0
    # m은 text에서 pattern이 시작되는 위치, i는 pattern에서 현재 비교되는 위치 (현재까지 일치한 개수)
    t_len = len(text)
    p_len = len(pattern)

    while m+i < t_len:

        if pattern[i] == text[m+i]:     # 패턴이 일치하는 경우
            if i == p_len-1:
                return m
            i += 1
        else:                           # 패턴이 일치하지 않는 경우
            if border[i] > -1:          # 현재까지 맞은게 있는 경우
                m = m + i - border[i]   # 맞은 개수만큼 건너뛰고, border[i] 위치부터 다시 비교
                i = border[i]
            else:                       # 현재까지 맞은게 없는 경우
                i = 0
                m += 1

    return -1