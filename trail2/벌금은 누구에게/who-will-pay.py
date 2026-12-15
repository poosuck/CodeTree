N, M, K = map(int, input().split())
student = [int(input()) for _ in range(M)]

# Please write your code here.

# N: 학생 수, M: 벌받은놈 번호, K: 달성시 아웃
# 학생 번호, 받은 벌칙횟수를 리스트로 저장
# student 리스트 순회하면서 해당 학생의 벌칙횟수 1 증가
    # k번 이상 벌칙 받은 학생 나오면 해당 학생 번호 출력
ans = -1
info = []
for i in range(N):
    info.append([i+1, 0])

for i in student:
    info[i-1][1] += 1
    if info[i-1][1] >= K:
        ans = info[i-1][0]
        break

print(ans)