n = int(input())
arr = [int(input()) for _ in range(n)]

# Please write your code here.
cnt = 1
max_cnt = 1

for i in range(n-1):
    if arr[i] < arr[i+1]:
        cnt += 1
    else:
        if cnt > max_cnt:
            max_cnt = cnt
        cnt = 1

if cnt > max_cnt:
    max_cnt = cnt
    
print(max_cnt)