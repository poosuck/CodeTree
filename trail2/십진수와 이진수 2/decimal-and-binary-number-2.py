def make_binary(num):
    
    if num // 2 == 0:
        ans.append(num % 2)
        return
    
    ans.append(num % 2)
    make_binary(num // 2)


N = input()

# Please write your code here.
N = int(N, 2)
N = N * 17

ans = []

make_binary(N)

ans = ans[::-1]

for i in ans:
    print(i, end='')