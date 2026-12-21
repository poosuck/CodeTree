n, t = map(int, input().split())
r, c, d = input().split()
r, c = int(r), int(c)

directions = {
    'U': (-1, 0),
    'D': (1, 0),
    'L': (0, -1),
    'R': (0, 1)
}

reverse = {
    'U': 'D',
    'D': 'U',
    'L': 'R',
    'R': 'L'
}

for _ in range(t):
    dr, dc = directions[d]
    nr, nc = r + dr, c + dc

    if 1 <= nr <= n and 1 <= nc <= n:
        r, c = nr, nc
    else:
        d = reverse[d]

print(r, c)