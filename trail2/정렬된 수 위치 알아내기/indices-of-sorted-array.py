n = int(input())
sequence = list(map(int, input().split()))
lst = []
for i in range(n):
    lst.append((i, sequence[i]))
# Please write your code here.

lst.sort(key=lambda x: (x[1], x[0]))

ans = [0] * n

for i in range(n):
    ans[lst[i][0]] = i+1

print(*ans)
