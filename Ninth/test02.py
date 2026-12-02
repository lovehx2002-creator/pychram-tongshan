class Car:

    """一次模拟汽车的尝试"""
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.recording = 0

    def get_descriptive_name(self):

        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def update_recording(self, num):
        if int(num) <= int(self.recording):
            print("lichengcuowu")
        else:
            self.recording = num
            print(f"the car run {self.recording}")

    def update2(self, num):
        if num < 0:
            print("里程数不能小于零")
        else:
            self.recording += num


my_car = Car('audi', 'A4', 2023)
print(my_car.get_descriptive_name())
print(f"这个车行驶了 {my_car.recording} miles")

my_car.recording = 23
print(f"这个车行驶了 {my_car.recording} miles")

my_car.update_recording('45')
#print(f"这个车行驶了 {my_car.recording} miles")
my_car.update_recording('23')

my_car.recording = 20
my_car.update2(78)
print(my_car.recording)

my_car.update2(-100)
