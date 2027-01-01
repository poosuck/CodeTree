n = int(input())
file_names = [input() for _ in range(n)]
ans = ''

for col in range(len(file_names[0])):
    a = []
    for row in range(len(file_names)):
        a.append(file_names[row][col])
    if len(set(a)) == 1:
        ans += file_names[row][col]

    else:
        ans += '?'
print(ans)
