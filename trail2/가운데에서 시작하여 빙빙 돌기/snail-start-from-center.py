#수

n = int(input())
grid = [[0] * n for _ in range(n)]

# Please write your code here.
def change_dir(now_dir):
    if now_dir == 'D':
        now_dir = 'R'
    elif now_dir == 'R':
        now_dir = 'U'
    elif now_dir == 'U':
        now_dir = 'L'
    elif now_dir == 'L':
        now_dir = 'D'

    return now_dir

dir = {
    'D': (1, 0),
    'R': (0, 1),
    'U': (-1, 0),
    'L': (0, -1)
}

arr = [[0] * n for _ in range(n)]
arr[n//2][n//2] = 1
row = col = n//2
now_dir = 'R'
cnt = 1
dist = 1

while cnt < n ** 2:
    for _ in range(2):
        nr, nc = dir[now_dir]

        for _ in range(dist):
            if cnt == n ** 2:
                break

            next_row = row + nr
            next_col = col + nc

            if (
                0 <= next_row < n
                and 0 <= next_col < n
                and arr[next_row][next_col] == 0
            ):
                row = next_row
                col = next_col
                cnt += 1
                arr[next_row][next_col] = cnt

        now_dir = change_dir(now_dir)
 
    dist += 1

for i in arr:
    for j in i:
        print(j, end=' ')
    print()
print()
