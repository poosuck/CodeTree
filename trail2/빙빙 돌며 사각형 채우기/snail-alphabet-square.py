#화

def change_dir(now_dir):
    if now_dir == 'D':
        now_dir = 'L'
    elif now_dir == 'R':
        now_dir = 'D'
    elif now_dir == 'U':
        now_dir = 'R'
    elif now_dir == 'L':
        now_dir = 'U'

    return now_dir


n, m = map(int, input().split())

# Please write your code here.
dir = {
    'D': (1, 0),
    'R': (0, 1),
    'U': (-1, 0),
    'L': (0, -1)
}

arr = [[0] * m for _ in range(n)]
arr[0][0] = 'A'
row = col = 0
now_dir = 'R'
cnt = 66

for i in range(n*m):

    nr, nc = dir[now_dir]
    next_row = row + nr
    next_col = col + nc

    if (
        0 <= next_row < n
        and 0 <= next_col < m
        and arr[next_row][next_col] == 0
    ):
        row = next_row
        col = next_col

        arr[next_row][next_col] = chr(cnt)

        cnt += 1
        if cnt == 91:
            cnt = 65

    else:
        now_dir = change_dir(now_dir)
        nr, nc = dir[now_dir]
        next_row = row + nr
        next_col = col + nc
        
        if (
            0 <= next_row < n
            and 0 <= next_col < m
            and arr[next_row][next_col] == 0
        ):
            row = next_row
            col = next_col

            arr[next_row][next_col] = chr(cnt)
            
            cnt += 1
            if cnt == 91:
                cnt = 65

for i in arr:
    for j in i:
        print(j, end=' ')
    print()

# A: 65 / Z: 90
