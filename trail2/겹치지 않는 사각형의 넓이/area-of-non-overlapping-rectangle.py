def make_square(x1, y1, x2, y2, num):
    for i in range(x1+OFFSET, x2+OFFSET):
        for j in range(y1+OFFSET, y2+OFFSET):
            arr[i][j] += num


x1 = [0] * 3
y1 = [0] * 3
x2 = [0] * 3
y2 = [0] * 3

x1[0], y1[0], x2[0], y2[0] = map(int, input().split())
x1[1], y1[1], x2[1], y2[1] = map(int, input().split())
x1[2], y1[2], x2[2], y2[2] = map(int, input().split())

# Please write your code here.

# 배열 생성
arr = [[0] * 2001 for _ in range(2001)]

# OFFSET 생성
OFFSET = 1001

# 사각형 3개니까 3번 반복
for i in range(3):

    # 마지막에 주어지는 사각형 M의 영역은 좌표평면에 -1하기
    if i == 2:
        make_square(x1[i], y1[i], x2[i], y2[i], -1)
    
    # 사각형 A, B의 영역은 좌표평면에 1로 표시
    else:
        make_square(x1[i], y1[i], x2[i], y2[i], 1)
         
# 좌표평면에서 1 카운트
cnt = 0
for i in range(len(arr)):
    for j in range(len(arr)):
        if arr[i][j] == 1:
            cnt += 1

print(cnt)