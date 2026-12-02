n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.

for i in range(n):
    if i % 2 == 0:
        temp = sorted(arr[:i+1])
        print(temp[len(temp)//2], end=' ')