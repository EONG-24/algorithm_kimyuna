def knapsack_01(weights: list[int], values: list[int], capacity: int) -> tuple[int, list[list[int]]]:
    """
    weights: 각 아이템의 무게 리스트 (길이 n)
    values:  각 아이템의 가치 리스트 (길이 n)
    capacity: 배낭 최대 무게 W
    반환값:
      (최대 가치 dp[n][capacity], DP 테이블 dp)
    """
    n = len(weights)
    # dp[i][cap]: 1~i번 아이템까지 고려했을 때, 용량 cap에서 만들 수 있는 최대 가치
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # 1-based 인덱스로 쓰기 쉽게 앞에 0 하나씩 추가
    w = [0] + weights
    v = [0] + values

    # i: 고려할 아이템 번호 (1~n), cap: 현재 배낭 용량 (1~capacity)
    for i in range(1, n + 1):
        for cap in range(1, capacity + 1):
            if w[i] > cap:
                # 현재 아이템 무게가 남은 용량보다 크면 못 넣음 -> 이전 아이템까지만 쓴 값 유지
                dp[i][cap] = dp[i - 1][cap]
            else:
                # 안 넣는 경우 vs 넣는 경우 중 더 큰 가치 선택
                not_take = dp[i - 1][cap]
                take = v[i] + dp[i - 1][cap - w[i]]
                dp[i][cap] = max(not_take, take)

    return dp[n][capacity], dp

# --- 필기 기준 실행 예시: 아이템 3개, 최대 무게 W = 5 ---
# 1번 아이템: 무게 2, 가치 3
# 2번 아이템: 무게 3, 가치 4
# 3번 아이템: 무게 4, 가치 5
weights = [2, 3, 4]
values = [3, 4, 5]
W = 5

max_val, dp_table = knapsack_01(weights, values, W)
print(f"아이템 {len(weights)}개, 최대 무게 {W}일 때 최대 가치:", max_val)

print("\nDP 테이블 (행: 아이템 0~3, 열: 용량 0~5):")
for idx, row in enumerate(dp_table):
    print(f"i={idx}: {row}")