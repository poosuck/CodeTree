class Length:
    def __init__(self, num, far):
        self.num = num
        self.far = far


n = int(input())
points = [(int(i), tuple(map(int, input().split()))) for i in range(n)]

ans = []
for num, points in points:
    point1, point2 = points
    far = abs(point1) + abs(point2)
    ans.append(Length(num+1, far))
# Please write your code here.

ans.sort(key=lambda x: (x.far, x.num))

for length in ans:
    print(length.num)


