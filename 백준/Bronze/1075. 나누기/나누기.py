n = int(input())
f = int(input())

n = n // 100 * 100

for _ in range(100):
    if n % f == 0:
        ans = str(n % 100)
        if len(ans) == 1:
            print('0' + ans)
        else:
            print(ans)
        break
    else:
        n += 1