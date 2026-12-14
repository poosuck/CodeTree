
N, M = map(int, input().split())

# A의 시간별 위치 기록
A = [0]
pos = 0

for _ in range(N):
    d, t = input().split()
    t = int(t)

    for _ in range(t):
        if d == 'L':
            pos -= 1
        else:
            pos += 1

        A.append(pos)

# B가 이동하면서 A와 만나는지 확인
pos = 0
time = 0
answer = -1

for _ in range(M):
    d, t = input().split()
    t = int(t)

    for _ in range(t):
        if d == 'L':
            pos -= 1
        else:
            pos += 1

        time += 1

        if answer == -1 and A[time] == pos:
            answer = time

print(answer)
