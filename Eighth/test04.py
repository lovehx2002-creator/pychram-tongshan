def greet(username):
    for user in username:
        print(f"hello {user}")


users = ["zhangsan", "lisi", "wangwu"]

greet(users)

def print_models(uncompleted, completed):
    for model in uncompleted:

        print(f"打印完成{model}")

        completed.append(model)

    uncompleted = []


    print(uncompleted)
    print(completed)

un1 = ['phone case', 'robort shell', 'suit']
finish = []

print_models(un1[:], finish)

print(un1)


ls = [1, 2, 3, 4]
ls1 = ls
print(id(ls))
print(id(ls1))

ls2 = ls[:]
print(id(ls2))