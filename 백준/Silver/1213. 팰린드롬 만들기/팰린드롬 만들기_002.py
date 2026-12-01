name = input()

# 알파벳 등장 횟수 저장할 리스트
alp_cnt = [0] * 26

# 홀수번 나온 알파벳이 1 이상이면 못만들기 때문에 확인 필요
odd_cnt = 0

gijun = ord('A')

# 숫자로 바꾼 후 A를 기준으로 차이를 계산해서 리스트 인덱스로 결정
for char in name:
    alp_cnt[ord(char) - gijun] += 1

# 리스트를 순회하면서 홀수개면 카운트 1 증가
for i in alp_cnt:
    if i % 2 == 1:
        odd_cnt += 1

# 2 이상이면 못만드니까 사과하기
if odd_cnt >= 2:
    print("I'm Sorry Hansoo")

else:
    # 왼쪽 절반 저장, 오른쪽은 왼쪽을 뒤집어서 붙일 예정
    left = []
    # 가운데 저장
    middle = ''

    for i in range(26):
        char = chr(i + gijun)
        cnt = alp_cnt[i]

        # 왼쪽 절반에 알파벳 추가
        left.extend(char * (cnt // 2))

        # 홀수 개수인 알파벳은 중앙에 배치
        if cnt % 2 == 1:
            middle = char

    left = ''.join(left)
    print(left + middle + left[::-1])