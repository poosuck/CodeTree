n, m = map(int, input().split())

d = []
t = []
for _ in range(n):
    direction, time = input().split()
    d.append(direction)
    t.append(int(time))

d2 = []
t2 = []
for _ in range(m):
    direction, time = input().split()
    d2.append(direction)
    t2.append(int(time))

# Please write your code here.

# 직선 하나 만들기
# a, b 둘 다 0에서 시작
# a, b의 이동 동선 순회하면서 매초마다 좌표 갱신
# 둘의 좌표가 일치하는 순간 break하고 몇초 걸렸는지 출력

# 각자 command 순회 끝났는데도 못만났으면 -1 출력

a_start = b_start = 0

# a 먼저 순회 후 리스트에 저장
a_log = []
for i in range(n):
    if d[i] == 'L':
        move = -1
    else:
        move = 1

    for _ in range(t[i]):
        a_start += move
        a_log.append(a_start)

b_log = []
for j in range(m):
    if d2[j] == 'L':
        move = -1
    else:
        move = 1

    for _ in range(t2[j]):
        b_start += move
        b_log.append(b_start)

ans = -1

for i in range(len(a_log)):
    if a_log[i] == b_log[i]:
        ans = i+1
        break

print(ans)