import sys

arr = [[0] * 9 for _ in range(9)]

for i in range(9) :
    arr[i] = list(map(int, sys.stdin.readline().split()))

m = -1

for i in range(9) :
    if m < max(arr[i]) :
        m = max(arr[i])
        x = i + 1
        y = arr[i].index(m) + 1

print(m)
print(x, y)