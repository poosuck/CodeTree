a, b, c = map(int, input().split())

# Please write your code here.

def find_minute(day, clock, minute):
    if (day, clock, minute) < (11, 11, 11):
        print(-1)
        
    else:
        A = B = C = 11

        ans1 = day - A
        ans2 = clock - B
        ans3 = minute - C

        result = (ans1 * 24 * 60) + (ans2 * 60) + ans3
        print(result)

find_minute(a, b, c)