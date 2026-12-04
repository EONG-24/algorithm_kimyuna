def ThueMorse(idx):
    # 인덱스 공식 방식
    if idx == 0:
        return 0
    if idx % 2 == 0:
        return ThueMorse(idx // 2)       # 짝수: 절반 위치 값 그대로
    return 1 - ThueMorse(idx // 2)       # 홀수: 절반 위치 값 반전 (1's complement)

# 확인: 3번항 (길이 8)
print("".join(str(ThueMorse(i)) for i in range(8)))  # 01101001
