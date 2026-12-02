n, k, t = input().split()
n, k = int(n), int(k)
str = [input() for _ in range(n)]

# Please write your code here.
str.sort()
for i in range(len(str)-1, -1, -1):
    if t != str[i][:len(t)]:
        str.remove(str[i])

print(str[k-1])