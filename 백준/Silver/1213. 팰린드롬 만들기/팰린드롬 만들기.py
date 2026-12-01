name = input()

alp_cnt = [0] * 26
odd_cnt = 0
기준 = ord('A')

for char in name:
    alp_cnt[ord(char) - 기준] += 1

for i in alp_cnt:
    if i % 2 == 1:
        odd_cnt += 1

if odd_cnt >= 2:
    print("I'm Sorry Hansoo")

else:
    left = []
    middle = ''

    for i in range(26):
        char = chr(i + 기준)
        cnt = alp_cnt[i]

        # 왼쪽 절반에 알파벳 추가
        left.extend(char * (cnt // 2))

        # 홀수 개수인 알파벳은 중앙에 배치
        if cnt % 2 == 1:
            middle = char

    left = ''.join(left)
    print(left + middle + left[::-1])