print("这是一个简易除法计算器")

while True:
    num1 = input("请输入第一个num：")

    if num1 == 'q':
        break

    num2 = input("请输入第二个数：")

    if num2 == 'q':
        break

    try:
        num3 = int(num1)/int(num2)

    except ZeroDivisionError:
        print("被除数不能为0")

    else:
        print(f"值 是 {num3}")

print(f"退出程序")