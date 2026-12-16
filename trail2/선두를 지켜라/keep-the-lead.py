n, m = map(int, input().split())

# Process A's movements
v = []
t = []
for _ in range(n):
    vi, ti = map(int, input().split())
    v.append(vi)
    t.append(ti)

# Process B's movements
v2 = [] # 속도
t2 = [] # 시간
for _ in range(m):
    vi, ti = map(int, input().split())
    v2.append(vi)
    t2.append(ti)

# Please write your code here.

# a, b의 위치를 기록할 리스트 만들어서 이동 기록 남기기
a_log = []
now = 0
for i in range(n):
    for _ in range(t[i]):
        now += v[i]
        a_log.append(now)

b_log = []
now = 0
for i in range(m):
    for _ in range(t2[i]):
        now += v2[i]
        b_log.append(now)

# 중복값 제거
for i in range(len(a_log)-1, -1, -1):
    if a_log[i] == b_log[i]:
        del a_log[i]
        del b_log[i]



# 순회하면서 서로 기록 앞지를때마다 카운트 1 증가
if a_log[0] > b_log[0]:
    now_first = 'a'
elif a_log[0] < b_log[0]:
    now_first = 'b'
else:
    now_first = 'no'

idx = 1
cnt = 0
while idx < len(a_log):
    # 값이 같으면 순위변동 없으니까 스킵
    if a_log[idx] == b_log[idx]:
        idx += 1
        continue
    
    # 순위가 바뀌었을때 
    if a_log[idx] > b_log[idx]:
        if now_first != 'a':
            cnt += 1
            now_first = 'a'

    elif a_log[idx] < b_log[idx]:
        if now_first != 'b':
            cnt += 1
            now_first = 'b'
    
    idx += 1

print(cnt)