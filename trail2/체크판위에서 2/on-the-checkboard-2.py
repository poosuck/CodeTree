R, C = map(int, input().split())
arr = [list(input().split()) for _ in range(R)]

# Please write your code here.
cnt = 0
# 첫번째 위치
for i in range(1, R-1):
    for j in range(1, C-1):
        # 두번째 위치
        for m in range(i+1, R-1):
            for n in range(j+1, C-1):
                # 색이 다른경우
                # 이전 좌표에서 1칸 떨어진 경우 cnt += 1
                if (
                    arr[0][0] != arr[i][j]
                    and arr[i][j] != arr[m][n]
                    and arr[m][n] != arr[R-1][C-1]
                ):
                    cnt += 1

print(cnt)