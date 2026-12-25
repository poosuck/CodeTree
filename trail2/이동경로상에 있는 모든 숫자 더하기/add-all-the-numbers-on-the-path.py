def 방향전환(char, 지금방향):
    if char == 'L':
        지금방향 -= 1
        if 지금방향 == -1:
            지금방향 = 3

    elif char == 'R':
        지금방향 += 1
        if 지금방향 == 4:
            지금방향 = 0

    return 지금방향


N, T = map(int, input().split())
str = input()
board = [list(map(int, input().split())) for _ in range(N)]

# Please write your code here.
dir = [(-1, 0), (0, 1), (1, 0), (0, -1)]

지금방향 = 0

dr = dc = N//2

ans = board[dr][dc]

for command in str:

    if command == 'F':
        row, col = dir[지금방향][0], dir[지금방향][1]

        if (
            0 <= dr + row < N
            and 0 <= dc + col < N
        ):
            dr += row
            dc += col
            ans += board[dr][dc]
            
        else:
            continue
    
    else:
        지금방향 = 방향전환(command, 지금방향)

print(ans)