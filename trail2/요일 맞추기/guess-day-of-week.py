m1, d1, m2, d2 = map(int, input().split())

# Please write your code here.
month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
week = [0, 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
today = 1

while True:
    # 목표 날짜 도달시 요일출력하고 종료
    if (
        m1 == m2
        and d1 == d2
    ):
        print(week[today])
        break
    
    # 미도달시 날짜 하루 더하기


    # 만약 해당 달에 해당하는 날짜 다 채우면 월 += 1
    if (m1, d1) > (m2, d2):
        if d1 == 1:
            m1 -= 1
            d1 = month[m1]
            today -= 1
        # 아니면 날짜만  += 1
        else:
            d1 -= 1
            today -= 1

        # 요일 순환
        if today == 0:
            today = 7
        
    else:
        # 만약 해당 달에 해당하는 날짜 다 채우면 월 += 1
        if d1 == month[m1]:
            m1 += 1
            d1 = 1
            today += 1
        # 아니면 날짜만  += 1
        else:
            d1 += 1
            today += 1

        # 요일 순환
        if today > 7:
            today = 1