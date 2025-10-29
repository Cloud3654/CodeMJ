import sys

length = int(input())
def isNotIAS(arr):
    for i in range(len(arr) // 2):
        if arr[-i - 1:] == arr[2 * (-i - 1):-i - 1]:
            return False
    return True

arr = []
def backTrack():
    if len(arr) == length:
        for i in arr:
            print(i, end = '')
        sys.exit(0)
    for i in range(1, 4):
        arr.append(i)
        if isNotIAS(arr):
            backTrack()
        del arr[-1]

backTrack()
