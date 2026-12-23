N = int(input())
moves = [tuple(input().split()) for _ in range(N)]
dir = [move[0] for move in moves]
dist = [int(move[1]) for move in moves]

# Please write your code here.
dirs = {
    'N' : (-1, 0),
    'S' : (1, 0),
    'W' : (0, -1),
    'E' : (0, 1)
}

nr = nc = 1000
arr = [[0] * 2001 for _ in range(2001)]

cnt = 0

def move(d, t):
    global cnt, nr, nc, ans
    
    direction = dirs[d]
    for i in range(t):
        nr += direction[0]
        nc += direction[1]
        if nr == 1000 and nc == 1000:
            cnt += 1
            ans = 1
            print(cnt)
            break

        else:
            cnt += 1

ans = 0
for i in range(N):
    move(dir[i], dist[i])
    if ans == 1:
        break


if ans == 0:
    print(-1)
