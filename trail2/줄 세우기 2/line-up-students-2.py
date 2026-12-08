n = int(input())
students = [
    (h, w, i + 1)
    for i, (h, w) in enumerate([tuple(map(int, input().split())) for _ in range(n)])
]

# Please write your code here.
class Info:
    def __init__(self, height, weight, num):
        self.h = height
        self.w = weight
        self.num = num

info = []

for i, j, k in students:
    info.append(Info(i, j, k))

info.sort(key=lambda x: (x.h, -x.w))

for i in info:
    print(i.h, i.w, i.num)