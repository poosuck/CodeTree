n = int(input())
sequence = list(map(int, input().split()))
lst = [0] * n
# Please write your code here.

# sequence에서 가장 앞의 작은 값을 찾아서 lst의 해당 인덱스에 찾은 순서대로 넣기
# 넣은 요소는 무한으로 바꾸기

for i in range(1, n+1):
    idx = sequence.index(min(sequence))

    lst[idx] = i
    sequence[idx] = float('inf')

print(*lst)