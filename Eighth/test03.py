def get_name(first, last):
    name = f"{first} {last}"
    return name

while True:
    print("请输入名字：")
    print("任何是时候输入q退出循环：")

    last = input("请你输入姓：")
    if last.lower() == "q":
        print('over')
        break

    first = input("请你输入名：")
    if first.lower() == "q":
        print("over")
        break


    name1 = get_name(first, last)
    print(f"hello {name1}")
