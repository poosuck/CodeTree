n = int(input())
x1, y1, x2, y2 = [], [], [], []

for _ in range(n):
    a, b, c, d = map(int, input().split())
    x1.append(a)
    y1.append(b)
    x2.append(c)
    y2.append(d)

OFFSET = 100
arr = [[0] * 201 for _ in range(201)]


# 색칠순서: 빨파빨파, 1 2 1 2로 색칠
# 좌표 갱신

def make_square(x1, x2, y1, y2, color):
    for i in range(x1+OFFSET, x2+OFFSET):
        for j in range(y1+OFFSET, y2+OFFSET):
            arr[i][j] = color

for i in range(n):
    if i % 2 == 0:
        make_square(x1[i], x2[i], y1[i], y2[i], 1)
    else:
        make_square(x1[i], x2[i], y1[i], y2[i], 2)

cnt = 0
for i in range(201):
    for j in range(201):
        if arr[i][j] == 2:
            cnt += 1

print(cnt)
