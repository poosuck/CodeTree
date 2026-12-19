def is_전염가능상태(개발자):
    # 감염 상태 여부 확인
    if (
        감염[개발자 -1] == 1
        and 전염[개발자 -1] > 0
    ):
        status = '가능'
    else:
        status = '불가능'

    return status


def 전염시키기(개발자1, 개발자2):
    개발자1_상태 = is_전염가능상태(개발자1)
    개발자2_상태 = is_전염가능상태(개발자2)

    if 개발자1_상태 == 개발자2_상태:
        # a, b 둘 다 전염 가능 상태일때: 둘 다 남은 전염 횟수 -1
        if 개발자1_상태 == '가능':
            전염[개발자1 -1] -= 1
            전염[개발자2 -1] -= 1
        # 둘 다 전염 가능상태 아니면 continue

    else:
        if 개발자1_상태 == '가능':
            전염[개발자1 -1] -= 1
            
            if 감염[개발자2 - 1] == 0:
                감염[개발자2 -1] = 1
                전염[개발자2 -1] = K

        elif 개발자2_상태 == '가능':
            전염[개발자2 -1] -= 1
            if 감염[개발자1 - 1] == 0:
                감염[개발자1 -1] = 1
                전염[개발자1 -1] = K


N, K, P, T = map(int, input().split())
handshakes = [tuple(map(int, input().split())) for _ in range(T)]
handshakes.sort(lambda x: x[0])
# Please write your code here.

# N: 개발자 수
# K: 감염 후 전염병 옮길 수 있는 횟수
# P: 감염된 개발자 번호
# T: 악수 기록

# 개발자 감염 여부 리스트,  1이 감염 0이 비감염
감염 = [0] * N
# 전염 남은 횟수 확인 리스트
전염 = [0] * N

# 초기 감염
감염[P-1] = 1
전염[P-1] = K
     
for i, j, k in handshakes:
    전염시키기(j, k)

for i in 감염:
    print(i, end='')