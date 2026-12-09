def digit_to_binary(num):

    # 나머지가 1 또는 0이면 반환
    if num == 1 or num == 0:
        binary.append(num)
        return
    
    # 2로 나눈 나머지 이진수 리스트에 추가
    binary.append(num % 2)

    # 몫은 계속 나눠야해서 함수에 다시 호출
    digit_to_binary(num // 2)
    

n = int(input())

# Please write your code here.

binary = []

digit_to_binary(n)

binary = binary[::-1]

for i in binary:
    print(i, end='')