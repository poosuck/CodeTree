first = input()
second = input()
third = input()

info = {
    'black': 1,
    'brown': 10,
    'red': 100,
    'orange': 1000,
    'yellow': 10000,
    'green': 100000,
    'blue': 1000000,
    'violet': 10000000,
    'grey': 100000000,
    'white': 1000000000
}

a = str(list(info.keys()).index(first))
b = str(list(info.keys()).index(second))
c = info[third]

print(int(a+b)*c)