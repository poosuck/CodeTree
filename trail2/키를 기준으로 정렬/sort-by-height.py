n = int(input())
name = []
height = []
weight = []

for _ in range(n):
    n_i, h_i, w_i = input().split()
    name.append(n_i)
    height.append(int(h_i))
    weight.append(int(w_i))

# Please write your code here.

info = []
for i in range(n):
    info.append((name[i], height[i], weight[i]))


info.sort(key=lambda x: x[1])

for a, b, c in info:
    print(a, b, c)


