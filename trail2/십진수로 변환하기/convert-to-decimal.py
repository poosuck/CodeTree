binary = input()

# Please write your code here.

n = len(binary)

ans = 0

binary = list(map(int, binary))

for i in range(n):
    ans = ans * 2 + binary[i]

print(ans)