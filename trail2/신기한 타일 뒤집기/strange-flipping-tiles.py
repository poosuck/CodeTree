n = int(input())
commands = [tuple(input().split()) for _ in range(n)]
x = []
dir = []
for num, direction in commands:
    x.append(int(num))
    dir.append(direction)

# Please write your code here.

color = ['G'] * 200001
now = 100001

# 고려할것
for i in range(n):
    # 1. 좌, 우 방향구별 + 시작칸 색칠
    if dir[i] == 'L':
        paint = 'W'
        color[now] = paint
        direction = -1
    else:
        paint = 'B'
        color[now] = paint
        direction = 1

    # 2. 이동
    # 3. 색칠
    for j in range(x[i]-1):
        now += direction
        color[now] = paint
        
    
print(color.count('W'), color.count('B'))