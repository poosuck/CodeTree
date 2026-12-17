n, m = map(int, input().split())

# Process robot A's movements
t = []
d = []
for _ in range(n):
    time, direction = input().split()
    t.append(int(time))
    d.append(direction)

# Process robot B's movements
t_b = []
d_b = []
for _ in range(m):
    time, direction = input().split()
    t_b.append(int(time))
    d_b.append(direction)

# Please write your code here.

anow = bnow = 0

# 0초의 시작 위치
a = [0]
b = [0]

# 로봇 A
for i in range(n):
    if d[i] == 'L':
        move = -1
    else:
        move = 1

    for _ in range(t[i]):
        anow += move
        a.append(anow)

# 로봇 B
for i in range(m):
    if d_b[i] == 'L':
        move = -1
    else:
        move = 1

    for _ in range(t_b[i]):
        bnow += move
        b.append(bnow)

# 이동이 더 짧은 쪽은 그만큼 마지막 위치 추가하기
while len(a) < len(b):
    a.append(a[-1])

while len(b) < len(a):
    b.append(b[-1])

# 만나는 횟수 계산
cnt = 0

# 서로 이전 위치가 달랐고 이번에는 같다면
for i in range(1, len(a)):
    if a[i - 1] != b[i - 1] and a[i] == b[i]:
        cnt += 1

print(cnt)