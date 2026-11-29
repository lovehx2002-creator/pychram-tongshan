current_number = 1

while current_number <= 5:
    print(current_number)
    current_number += 1

message = ""

# while message != "退出":
#     message = input("please : ")
#     if message != '退出':
#         print(message)
#
active = True

#
# while active:
#     message = input("please enter:")
#     if message.lower() == "quit":
#         break
#     else:
#         print(message)

print("game over")

current_number = 0

while current_number <= 10:
    current_number += 1
    if current_number % 2 == 0:
        continue
    print(current_number)

