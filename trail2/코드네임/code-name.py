MAX_N = 5


class People:
    def __init__(self, codename, score):
        self.codename = codename
        self.score = score


users = []

for _ in range(MAX_N):
    codename, score = input().split()
    users.append((codename, int(score)))

lowest_people = min(users, key=lambda x: x[1])

print(*lowest_people)