T = int(input())

for tc in range(1, T+1):
    a, b = map(int, input().split())
    ans = pow(a, b, 10)
    
    if ans == 0:
        ans = 10
        
    print(f'{ans}')