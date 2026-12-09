def change_num(num, target):
    
    if num // target == 0:
        ans.append(num % target)
        return
    
    ans.append(num % target)
    change_num(num // target, target)


N, B = map(int, input().split())

ans = []
change_num(N, B)
ans = ans[::-1]

for i in ans:
    print(i, end='')