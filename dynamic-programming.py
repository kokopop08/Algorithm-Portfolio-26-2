"""
#기본 재귀 버전 O(2^n)
def fib(n):
    if n == 0:
        return 0
    if n == 1 or n == 2:
        return 1

    return fib(n - 1) + fib(n - 2)

"""


"""
#반복 버전 (Bottom-up) O(n)
def iter_fib(n):
    if n <= 1:
        return n

    FT = [0] * (n + 1)
    FT[1] = 1

    for i in range(2, n + 1):
        FT[i] = FT[i - 1] + FT[i - 2]

    return FT[n]

"""


"""
#재귀 버전 (Top-down) O(n)
def memo_fib(n, memo=None):
    if memo is None:
        memo = [0, 1] + [-1] * (n - 1)

    if n <= 1:
        return n

    if memo[n] != -1:
        return memo[n]

    memo[n] = memo_fib(n - 1, memo) + memo_fib(n - 2, memo)
    return memo[n]

"""


"""
#행렬 거듭제곱 버전 O(log n)
import numpy as np


def matrix_Multiply(A, B):
    res = np.matmul(np.array(A), np.array(B))
    return res.tolist()


def matrix_Power(A, n):
    if n > 1:
        A = matrix_Power(A, n // 2)
        A = matrix_Multiply(A, A)

        if n % 2:
            B = [[1, 1], [1, 0]]
            A = matrix_Multiply(A, B)

    return A


def log_fib(n):
    if n == 0:
        return 0
    if n == 1 or n == 2:
        return 1

    X = [[1, 1], [1, 0]]
    Y = matrix_Power(X, n - 1)
    return Y[0][0]

"""

"""
#경로찾기 문제  O(n^2)
def matrixPath(m):
    n = len(m)
    c = [[0] * n for _ in range(n)]

    c[0][0] = m[0][0]

    for i in range(1, n):
        c[i][0] = m[i][0] + c[i - 1][0]

    for j in range(1, n):
        c[0][j] = m[0][j] + c[0][j - 1]

    for i in range(1, n):
        for j in range(1, n):
            c[i][j] = m[i][j] + min(c[i - 1][j], c[i][j - 1])

    return c[n - 1][n - 1]

"""


"""
#LCS 실제 문자열 찾기 O(mn)
def LCS(X, Y):
    m = len(X)
    n = len(Y)

    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    index = dp[m][n]
    lcs = [""] * (index + 1)
    lcs[index] = ""

    i = m
    j = n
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

    return ''.join(lcs)

"""


"""
#행렬 곱셈 순서  O(n^3)
def matrixChain(p):
    n = len(p) - 1
    m = [[0] * (n + 1) for _ in range(n + 1)]

    for r in range(1, n):
        for i in range(1, n - r + 1):
            j = i + r
            m[i][j] = float('inf')

            for k in range(i, j):
                q = m[i][k] + m[k + 1][j] + p[i - 1] * p[k] * p[j]
                if q < m[i][j]:
                    m[i][j] = q

    return m[1][n]

"""

"""

#2차원 누적합 및 구간 합// 누적합 O(n^2) / 구간합 O(1)
def prefix_sum(data):
    n = len(data)
    dp = [[0] * (n + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, n + 1):
            dp[i][j] = dp[i][j - 1] + dp[i - 1][j] - dp[i - 1][j - 1] + data[i - 1][j - 1]

    return dp


def range_sum(dp, x1, y1, x2, y2):
    return dp[x2][y2] - dp[x2][y1 - 1] - dp[x1 - 1][y2] + dp[x1 - 1][y1 - 1]

"""