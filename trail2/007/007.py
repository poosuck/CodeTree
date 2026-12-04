secret_code, meeting_point, time = input().split()
time = int(time)

# Please write your code here.

class Mission:
    def __init__(self, code, point, time):
        self.code = secret_code
        self.point = meeting_point
        self.time = time


mission = Mission(secret_code, meeting_point, time)
print(f'secret code : {mission.code}')
print(f'meeting point : {mission.point}')
print(f'time : {mission.time}')