def greet(username):
    '''显示简单问候语'''
    print(f"hello ! {username}")

greet("zheng")

# def describe_pet(animal= "猫", name= "xiao hei"):
#     print(f"i have {animal} ,its name is {name.title()}")
#
# describe_pet("dog","xiao hei")
#
#
# describe_pet(name= "xiao bai")

def describe_pet(name, animal= "猫"):
    print(f"i have {animal} ,its name is {name.title()}")

describe_pet("dog","xiao hei")


describe_pet('doudou')