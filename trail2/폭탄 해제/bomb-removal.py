unlock_code, wire_color, seconds = input().split()
seconds = int(seconds)

# Please write your code here.

class Unlock:
    def __init__(self, code, color, seconds):
        self.code = unlock_code
        self.color = wire_color
        self.seconds = seconds

Unlock = Unlock(unlock_code, wire_color, seconds)
Unlock.code
print(f'code : {Unlock.code}')
print(f'color : {wire_color}')
print(f'second : {seconds}')