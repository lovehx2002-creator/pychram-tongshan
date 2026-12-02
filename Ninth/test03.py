class Car:

    def __init__(self, color, make):
        self.color = color
        self.make = make

    def recording(self, miles):
        print(f"车已经跑了{miles}")



# 继承
class Super_Car(Car):
    '''跑车类的定义，从car当中继承'''

    def __init__(self, color, make, model):
        self.model = model
        self.baterize = Batter(90)
        """初始化父类的属性
        让子类，能够直接和父类的属性一致，super"""
        super().__init__(color, make)

    def recording(self):
        print(f"这是一个新车，还没有里程数")

class Batter():
    def __init__(self, battery = 40):
        self.batter = battery

    def perscribe(self):
        print(f"the battery is {self.batter}")

    def mile(self):
        print(f"the miles is {self.batter * 4} km")

car1 = Super_Car('red', 'German', 'xiaomi')
print(car1.make) # 使用 了 super， 把父类的属性直接添加到子类

car1.recording()  # 这个子类直接可以继承了父类的方法

print(car1.model) #这个是子类特有的属性
#car1.baterize = 80

car1.baterize.perscribe()# 用类来创建了一个属性，并且能够使用类当中的方法
car1.baterize.mile()  #提高了程序的扩展性

car2 = Car('green', 'china')
print(car2.recording(894))

print(car2.make)
print(car2.color)


