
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


def make_square(a, b, c, d, color):
    for i in range(a + OFFSET, c + OFFSET):
        for j in range(b + OFFSET, d + OFFSET):
            arr[i][j] = color


# 직사각형을 순서대로 색칠
for i in range(n):
    if i % 2 == 0:
        color = 1  # 빨간색
    else:
        color = 2  # 파란색

    make_square(x1[i], y1[i], x2[i], y2[i], color)


# 파란색 영역의 넓이 구하기
total = 0

for row in arr:
    total += row.count(2)

print(total)
