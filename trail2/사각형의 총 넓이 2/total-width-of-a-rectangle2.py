n = int(input())
x1, y1, x2, y2 = [], [], [], []
for _ in range(n):
    a, b, c, d = map(int, input().split())
    x1.append(a)
    y1.append(b)
    x2.append(c)
    y2.append(d)

# Please write your code here.

# 좌표평면 제작
arr = [[0] * 201 for _ in range(201)]
# offset 제작
OFFSET = 101
# 직사각형 그리기
def make_square(x1, y1, x2, y2):
    for i in range(x1 + OFFSET, x2 + OFFSET):
        for j in range(y1 + OFFSET, y2 + OFFSET):
            arr[i][j] = 1


for i in range(n):
    make_square(x1[i], y1[i], x2[i], y2[i])


# 0이 아닌것만 카운트
cnt = 0
for i in range(len(arr)):
    for j in range(len(arr)):
        if arr[i][j] != 0:
            cnt += 1

print(cnt)