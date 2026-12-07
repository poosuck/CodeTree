class Student:
    def __init__(self, name, height, weight):
        self.name = name
        self.height = height
        self.weight = weight

n = 5
info = []

for _ in range(n):
    name, height, weight = input().split()
    info.append(Student(name, int(height), float(weight)))
    

# Please write your code here.

info.sort(key=lambda x: (x.name))
print('name')

for student in info:
    print(student.name, student.height, student.weight)

print()

info.sort(key=lambda x: (-x.height))
print('height')

for student in info:
    print(student.name, student.height, student.weight)