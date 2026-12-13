n, t = map(int, input().split())
arr = list(map(int, input().split()))

# Please write your code here.

# t보다 크다면 카운트 1
# 해당 인덱스를 기준으로 다음 인덱스가 더 크다면 카운트 1
# 아니면 갱신하고 카운트 1로 초기화

max_cnt = 0
cnt = 0

# 순회
for i in range(n):
    # i 요소가 t보다 크다면
    if arr[i] > t:
        cnt += 1
        
    else:
        if cnt > max_cnt:
            max_cnt = cnt
        cnt = 0

if cnt > max_cnt:
    max_cnt = cnt

print(max_cnt)