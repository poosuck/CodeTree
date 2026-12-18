N, M = map(int, input().split())

# Process A's movements
v = []
t = []
for _ in range(N):
    vi, ti = map(int, input().split())
    v.append(vi)
    t.append(ti)

# Process B's movements
v2 = []
t2 = []
for _ in range(M):
    vi, ti = map(int, input().split())
    v2.append(vi)
    t2.append(ti)

# Please write your code here.

A = [0]
B = [0]

# A의 시간별 위치 저장
for i in range(N):
    for j in range(t[i]):
            A.append(A[-1] + v[i])

# B의 시간별 위치 저장
for i in range(M):
    for j in range(t2[i]):
        B.append(B[-1] + v2[i])

# 선두 조합 비교
ans = 0
prev = 0

for i in range(1, len(A)):
        if A[i] > B[i]:
            now = 1
        elif A[i] < B[i]:
            now = 2
        else:
            now = 3

        if prev != now:
            ans += 1

        prev = now

print(ans)