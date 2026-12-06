n = int(input())
students = [tuple(map(int, input().split())) + (i + 1,) for i in range(n)]

# Please write your code here.
class Student:
    def __init__(self, tall, height, num):
        self.tall = tall
        self.height = height
        self.num = num

a = []

for tall, height, num in students:
    a.append(Student(tall, height, num))

a.sort(key=lambda x: (-x.tall, -x.height, x.num))

for student in a:
    print(student.tall, student.height, student.num)