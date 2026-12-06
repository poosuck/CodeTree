class Score:
    def __init__(self, name, score1, score2, score3):
        self.name = name
        self.score1 = score1
        self.score2 = score2
        self.score3 = score3

n = int(input())

total = []

for _ in range(n):
    name, score1, score2, score3 = input().split()
    total.append(Score(name, int(score1), int(score2), int(score3)))
    
total.sort(key=lambda x: x.score1 + x.score2 + x.score3)

for student in total:
    print(student.name, student.score1, student.score2, student.score3)