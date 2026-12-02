class Dog:
    '''一次模拟小狗的简单尝试'''

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sit(self, xingqing):
        '''模拟小狗收到命令时坐下'''
        print(f"{self.name} is{xingqing} now setting")

    def roll(self):
        print(f"{self.name} rolled over")

    def age1(self):
        print(f"{self.age} is his age")


dog1 = Dog('xiaohei','15')
dog2 = Dog('wangcai', '6')

dog1.sit('haha')
dog1.age1()

dog2.sit('bukaixin')
dog2.age1()
print(f"{dog2.age} and {dog2.name}")