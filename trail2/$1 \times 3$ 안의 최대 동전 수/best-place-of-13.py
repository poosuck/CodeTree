n = int(input())
arr = [list(map(int, input().split())) for _ in range(n)]

ans = 0

for r in range(n):
    for c in range(n - 2):
        ans = max(ans, sum(arr[r][c:c+3]))

print(ans)