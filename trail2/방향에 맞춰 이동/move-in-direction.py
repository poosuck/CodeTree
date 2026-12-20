n = int(input())
moves = [tuple(input().split()) for _ in range(n)]
# Please write your code here.

dx = dy = 0

direction = {
    'N' : (1, 0),
    'S' : (-1, 0),
    'W' : (0, -1),
    'E' : (0, 1)
}

for dir, move in moves:
    ny, nx = direction[dir]
    for _ in range(int(move)):
        dx += nx
        dy += ny

print(dx, dy)

