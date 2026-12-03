"""
#2원, 5원짜리 동전으로 n원을 만들 때 최소 동전 개수 구하는 코드

def min_coins(n):
    if n == 0:
        return 0

    # n이 5 미만일 때 에러가 나지 않는 최소 크기
    coin = [-1] * max(n + 1, 6)

    coin[1] = -1
    coin[2] = 1
    coin[3] = -1
    coin[4] = 2
    coin[5] = 1

    #6부터 목표 금액(n)까지 테이블 채우기
    for i in range(6, n + 1):
        c2 = coin[i - 2]  # 2원짜리 동전을 마지막에 쓰는 경우
        c5 = coin[i - 5]  # 5원짜리 동전을 마지막에 쓰는 경우

        # -1(불가능한 경우) 제외하고 최솟값 선택
        if c2 != -1 and c5 != -1:
            coin[i] = min(c2, c5) + 1
        elif c2 != -1:
            coin[i] = c2 + 1
        elif c5 != -1:
            coin[i] = c5 + 1
        else:
            coin[i] = -1

    return coin[n]


# 테스트 출력 (1원 ~ 25원)
for money in range(1, 26):
    print(f"{money}원 -> 최소 동전 개수: {min_coins(money)}")
"""

"""
# 0/1 Knapsack

n = 4  # 물건 개수
W = 5  # 배낭 최대 무게

# 1번 물건부터 인덱스 1로 맞추기 위해  0 추가 
weight  = [0, 2, 3, 4, 5]  # 무게 (w_i)
benefit = [0, 3, 4, 5, 6]  # 이익 (b_i)

# 2차원 표 B 만들고 전부 0으로 초기화 
B = []
for i in range(n + 1):
    B.append([0] * (W + 1))

# 1. 표 채우기 
for i in range(1, n + 1):        # 물건을 하나씩 추가
    for w in range(0, W + 1):    # weight를 하나씩 증가
        if weight[i] <= w:
            if benefit[i] + B[i - 1][w - weight[i]] > B[i - 1][w]:
                B[i][w] = benefit[i] + B[i - 1][w - weight[i]]
            else:
                B[i][w] = B[i - 1][w]
        else:
            B[i][w] = B[i - 1][w]

print("최대 이익:", B[n][W])  


i = n
k = W
while i > 0 and k > 0:
    if B[i][k] != B[i - 1][k]:
        print(f"{i}번 물건 추가")
        k = k - weight[i]  # 현재 i의 무게를 먼저 빼고
        i = i - 1          # i 감소
    else:
        i = i - 1

"""