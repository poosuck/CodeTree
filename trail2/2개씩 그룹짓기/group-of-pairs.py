n = int(input())
nums = list(map(int, input().split()))

nums.sort()
max_score = float('-inf')

for i in range(n):
    score = nums[i] + nums[-i-1]
    max_score = max(max_score, score)

print(max_score)