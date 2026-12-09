def binary(num, target):
    if num // target == 0:
        ans.append(num % target)
        return
    
    ans.append(num % target)
    binary(num // target, target)


a, b = map(int, input().split())
n = input()

# Please write your code here.

n = int(n, a)

ans = []
binary(n, b)
ans = ans[::-1]

for i in ans:
    print(i, end='')
