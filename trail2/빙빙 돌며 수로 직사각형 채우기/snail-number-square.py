n, m = map(int, input().split())
arr = [[0] * m for _ in range(n)]

# Please write your code here.
dir = {
    'U' : (-1, 0),
    'D' : (1, 0),
    'L' : (0, -1),
    'R' : (0, 1)
}

# 방향 전환
re_dir = {
    'R' : 'D',
    'D' : 'L',
    'L' : 'U',
    'U' : 'R'
}

arr[0][0] = 1
r = c = 0

cnt = 2
now_dir = 'R'
dr, dc = dir[now_dir]

while cnt <= n*m:

    nr = dr + r
    nc = dc + c

    if (
        0 <= nr < n
        and 0 <= nc < m
        and arr[nr][nc] == 0
    ):
        r = nr
        c = nc
        arr[r][c] = cnt
        cnt += 1

    else:
        now_dir = re_dir[now_dir]
        dr, dc = dir[now_dir]

# 출력
for i in range(n):
    for j in range(m):
        print(arr[i][j], end=' ')
    print()