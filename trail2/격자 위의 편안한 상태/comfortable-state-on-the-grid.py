def paint(row, col):
    arr[row][col] = 1


def is_comfortable(row, col):
    dir = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    cnt = 0
    for i in range(4):
        direction = dir[i]
        dr = row
        dc = col

        nr = dr + direction[0]
        nc = dc + direction[1]
        if (
            0 <= nr < n+1
            and 0 <= nc < n+1
            and arr[nr][nc] == 1
        ):
            cnt += 1
        
    if cnt == 3:
        return 1
    else:
        return 0


n, m = map(int, input().split())
points = [tuple(map(int, input().split())) for _ in range(m)]

# Please write your code here.

arr = [[0] * (n+1) for _ in range(n+1)]

for row, col in points:
    paint(row, col)
    print(is_comfortable(row, col))
