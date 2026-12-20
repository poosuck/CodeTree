dirs = input()

# Please write your code here.

dx = dy = 0
looking = 0
ny = [1, 0, -1, 0]
nx = [0, 1, 0, -1]

for command in dirs:
    if command == 'L':
        looking -= 1
        if looking < 0:
            looking = 3
    elif command == 'R':
        looking += 1
        if looking > 3:
            looking = 0
    else:
        dx += nx[looking]
        dy += ny[looking]

print(dx, dy)
    