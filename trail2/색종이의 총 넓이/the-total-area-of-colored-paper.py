n = int(input())
points = [tuple(map(int, input().split())) for _ in range(n)]
x, y = zip(*points)
x, y = list(x), list(y)

# Please write your code here.
def make_square(a, b):
    for i in range(a+OFFSET, a+8+OFFSET):
        for j in range(b+OFFSET, b+8+OFFSET):
            arr[i][j] = 1


arr = [[0] * 201 for _ in range(201)]
OFFSET = 101

for i in range(n):
    make_square(x[i], y[i])

cnt = 0
for i in range(201):
    for j in range(201):
        if arr[i][j] == 1:
            cnt += 1

print(cnt)