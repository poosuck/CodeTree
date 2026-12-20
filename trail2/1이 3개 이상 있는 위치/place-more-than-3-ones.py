def search(row, col):
    # 상하좌우 순회
    # 범위를 벗어나지 않는 상하좌우 칸에서 1이 3개 이상이면 카운트 += 1
    global ans

    dx = [-1, 1, 0, 0]
    dy = [0, 0, -1, 1]

    cnt = 0

    for i in range(4):
        nx = row
        ny = col

        nx += dx[i]
        ny += dy[i]

        if (
            0 <= nx < n
            and 0 <= ny < n
            and grid[nx][ny] == 1
        ):
            cnt += 1
    
    if cnt >= 3:
        ans += 1


n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

ans = 0

for i in range(n):
    for j in range(n):
        search(i, j)

print(ans)