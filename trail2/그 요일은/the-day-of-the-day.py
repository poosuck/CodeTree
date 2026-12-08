m1, d1, m2, d2 = map(int, input().split())
A = input()

# Please write your code here.

# 요일 리스트 설정
weeks = [0, 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

# 월별로 일자 리스트 설정
month = [0, 31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

week_cnt = 0
today = weeks.index(A)
now = 1

if now == today:
    week_cnt += 1

# m2, d2에 도달할때까지
while True:
    # 목표 일자 도달시 중단
    if (
            m1 == m2
            and d1 == d2
    ):
        print(week_cnt)
        break

    else:
        # 만악에 해당 월의 일수 달성시
        if d1 >= month[m1]:
            # 월 += 1
            m1 += 1
            # 일 초기화
            d1 = 1
            now += 1

        # 아니라면 일 += 1
        else:
            d1 += 1
            now += 1

        # 요일 순환
        if now > 7:
            now = 1

        if now == today:
            week_cnt += 1