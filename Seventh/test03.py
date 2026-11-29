unconfrimed_users = ['jack', 'ross', 'hailun']
confrimed_users = []

while unconfrimed_users:
    current_user = unconfrimed_users.pop()
    print(f"yanzhengyonghu: {current_user}")
    confrimed_users.append(current_user)

print(unconfrimed_users)
print(confrimed_users)

pets = ['dog', 'cat', 'dog', 'banana', 'rabbit']

while 'dog' in pets:
    pets.remove('dog') #一次只能删一个，多次删除
    print(pets)


response = {}
active = True
while active:
    name = input("请你输入名字:")
    if name.lower() == "quit":
        active = False
        break
    address = input("请你输入地址：")
    response[name] = address

print(response.items())