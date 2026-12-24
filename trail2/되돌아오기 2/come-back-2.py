commands = input()

지금방향 = 0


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


directions = {
    '0': (-1, 0),
    '1': (0, 1),
    '2': (1, 0),
    '3': (0, -1)
}

direction = directions[str(지금방향)]
nr = nc = 0
cnt = 0
found = False

for i in commands:
    cnt += 1

    if i == 'F':
        nr += direction[0]
        nc += direction[1]

        if nr == 0 and nc == 0:
            found = True
            print(cnt)
            break

    else:
        지금방향 = 방향전환(i, 지금방향)
        direction = directions[str(지금방향)]

if found == False:
    print(-1)