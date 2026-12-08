m1, d1, m2, d2 = map(int, input().split())

# Please write your code here.

# 시작 월, 일 설정
# 일자 카운트 변수 지정
cnt = 1
# 각 월마다 몇일까지 있는지 리스트로 정리
month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

while True:
    # 종료 월, 일이 될때까지
    if (
        m1 == m2
        and d1 == d2
    ):
        print(cnt)
        break

    # 만약에 일자가 해당 달의 일자를 넘어가면
    if d1 > month[m1]:
        # 월 += 1
        m1 += 1
        # 일 = 1로 초기화
        d1 = 1
    
    # 안넘어가면 일만 += 1
    else:
        d1 += 1
        cnt += 1