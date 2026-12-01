"""
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    left = merge_sort(left)
    right = merge_sort(right)

    return merge(left, right)


def merge(left, right):
    merged = list()햣 
    while left and right:
        if left[0] < right[0]:
            merged.append(left.pop(0))
        else:
            merged.append(right.pop(0))

    if left:
        merged += left
    if right:
        merged += right

    return merged
    
"""



"""

def Power(base, exp):
    if exp == 0:
        return 1

    stack = []
    while exp > 1:
        stack.append(exp % 2)
        exp //= 2


    result = base
    while stack:
        remainder = stack.pop()
        if remainder == 0:
            result = result * result
        else:
            result = result * result * base

    return result

"""

"""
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


def Fibonacci(n):
    if n == 0:
        return 0
    if n == 1 or n == 2:
        return 1

    X = [[1, 1], [1, 0]]
    Y = matrix_Power(X, n - 1)
    return Y[0][0]

"""


"""
#재귀 버전
def ThueMorse(idx):
    if idx == 0:
        return 0
    if idx == 1:
        return 1

    if idx % 2 == 0:
        return ThueMorse(idx // 2)
    else:
        return 1 - ThueMorse(idx // 2)
        
"""

"""
#반복 버전
def ThueMorse_list(idx):
    morse = [0, 1]
    j = 2
    while j <= idx:
        morse += [1 - x for x in morse]
        j *= 2
    return morse[idx]
    
"""