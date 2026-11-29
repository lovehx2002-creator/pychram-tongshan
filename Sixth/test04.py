user1 = {
    'username' : 'aa',
    'first' : 'bb',
    'last' : 'cc'
}

for key, value in user1.items():
    print(f"key : {key}") #键在前 把所有的键拿出来了 但是是单个的
    print(f"value : {value}\n") #值在后

for key in user1.keys():
    print(key)

for value in user1.values():
    print(value)

print(type(user1.keys()))
user2 = list(user1.keys())

print(type(user2))

if 'eras' not in user1.keys():
    print("esra is not in")

for name in sorted(user1.keys(), reverse= True):
    print(name.title())