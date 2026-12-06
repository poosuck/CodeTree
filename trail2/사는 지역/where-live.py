class Info:
    def __init__(self, name, address, region):
        self.name = name
        self.address = address
        self.region = region


n = int(input())
name = []
address = []
region = []

for _ in range(n):
    name_value, address_value, region_value = input().split()
    name.append(name_value)
    address.append(address_value)
    region.append(region_value)

# Please write your code here.
result = name.index(max(name))

target_info = Info(name[result], address[result], region[result])

print(f'name {target_info.name}')
print(f'addr {target_info.address}')
print(f'city {target_info.region}')