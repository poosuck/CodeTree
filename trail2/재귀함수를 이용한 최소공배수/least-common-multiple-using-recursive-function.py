n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.


def f(target, num1, num2):

    if (
        target % num1 == 0
        and target %  num2 == 0
    ):
        return target
    
    return f(target + max(num1, num2), num1, num2)


result = arr[0]

for i in range(1, len(arr)):
    result = f(max(result, arr[i]), result, arr[i])

print(result)