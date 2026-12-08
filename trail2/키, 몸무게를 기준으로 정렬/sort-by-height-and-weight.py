class Info:
    def __init__(self, name, height, weight):
        self.name = name
        self.height = height
        self.weight = weight


n = int(input())
info = []

for _ in range(n):
    name, height, weight = input().split()
    info.append(Info(name, int(height), int(weight))) 

# Please write your code here.
info.sort(key=lambda x: (x.height, -x.weight))

for people in info:
    print(people.name, people.height, people.weight)