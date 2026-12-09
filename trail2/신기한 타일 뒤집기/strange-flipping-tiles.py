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

for i in range(n):
    # 진행할 방향 설정
    direction = dir[i]

    # 진행할 횟수 설정
    for j in range(x[i]):
        # 왼쪽이라면
        if direction == 'L':
            # 현재 좌표 하얀색으로 바꾸고 이전 좌표로 이동
            color[now] = 'W'
        
        # 오른쪽이라면
        else:
            # 현재 좌표 검은색으로 변경
            color[now] = 'B'
            # 이후 좌표로 이동
    
        if j < x[i]-1:
            if direction == 'L':
                now += 1
            else:
                now -= 1



print(color.count('W'), color.count('B'))          