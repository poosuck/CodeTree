n = int(input())
date = []
day = []
weather = []

for _ in range(n):
    d, dy, w = input().split()
    date.append(d)
    day.append(dy)
    weather.append(w)

# Please write your code here.

class Weather:
    def __init__(self, date, day, weather):
        self.date = date
        self.day = day
        self.weather = weather

min_date = '9999-12-31'
result = 0

for i in range(n):
    if weather[i] == 'Rain':
        if date[i] < min_date:
            min_date = date[i]
            result = i

# 날씨가 비인것중에 날짜가 가장 빠른것
weather = Weather(date[result], day[result], weather[result])

print(f'{weather.date} {weather.day} {weather.weather}')