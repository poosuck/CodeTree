
x1, y1, x2, y2 = [0]*2, [0]*2, [0]*2, [0]*2
x1[0], y1[0], x2[0], y2[0] = map(int, input().split())
x1[1], y1[1], x2[1], y2[1] = map(int, input().split())

OFFSET = 1000
arr = [[0]*2001 for _ in range(2001)]


def make_square(a, b, c, d):
    for i in range(a+OFFSET, c+OFFSET):
        for j in range(b+OFFSET, d+OFFSET):
            arr[i][j] += 1


# 두 직사각형 표시
for i in range(2):
    make_square(x1[i], y1[i], x2[i], y2[i])

# 최소, 최대 좌표 초기화
min_row = 2001
min_col = 2001
max_row = -1
max_col = -1

# 첫 번째 직사각형 범위만 탐색
for i in range(x1[0]+OFFSET, x2[0]+OFFSET):
    for j in range(y1[0]+OFFSET, y2[0]+OFFSET):

        # 겹치지 않은 잔해물 발견
        if arr[i][j] == 1:
            min_row = min(min_row, i)
            max_row = max(max_row, i)
            min_col = min(min_col, j)
            max_col = max(max_col, j)

# 잔해물이 없는 경우
if max_row == -1:
    print(0)

# 잔해물이 있는 경우
else:
    height = max_row - min_row + 1
    width = max_col - min_col + 1

    print(height * width)
