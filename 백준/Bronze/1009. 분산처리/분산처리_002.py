T = int(input())

for tc in range(1, T+1):
    a, b = map(int, input().split())
    
    b = b % 4
    if b == 0:
        b = 4
    
    ans = (a**b) % 10
    
    if ans == 0:
        ans = 10

    print(f'{ans}')