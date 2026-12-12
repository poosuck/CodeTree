N = int(input())
arr = [int(input()) for _ in range(N)]

# Please write your code here.

# 양수면 y, 음수면 n으로 변환
for i in range(N):
    if arr[i] > 0:
        arr[i] = 'y'
    else:
        arr[i] = 'n'

max_cnt = 0
cnt = 1

# 순회하면서 같으면 카운트 증가, 다르면 갱신여부 판단 및 카운트 초기화
for i in range(N-1):
    if arr[i] == arr[i+1]:
        cnt += 1
    else:
        if cnt > max_cnt:
            max_cnt = cnt
        cnt = 1

if cnt > max_cnt:
    max_cnt = cnt

print(max_cnt)