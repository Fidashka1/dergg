print("Hello World")
print("Hello students")


# import random
#
# class Human:
#     def __init__(self, name):
#         self.name = name
#         self.money = 100
#         self.gladness = 50
#         self.satiety = 50
#         self.home = House()
#         self.car = Auto()
#         self.job = Job()
#
#     def eat(self):
#         if self.home.food < 5:
#             self.shopping("food")
#         self.satiety += 5
#         self.home.food -= 5
#
#     def work(self):
#         if self.car.drive():
#             self.money += self.job.salary
#             self.gladness -= self.job.gladness_less
#             self.satiety -= 4
#
#     def shopping(self, item):
#         if item == "food":
#             self.money -= 50
#             self.home.food += 50
#         elif item == "fuel":
#             self.money -= 100
#             self.car.fuel += 100
#         else:
#             self.money -= 15
#             self.gladness += 10
#
#     def live(self, day):
#         print(f"\nDay {day} of {self.name}")
#
#         if self.satiety < 20:
#             self.eat()
#         elif self.gladness < 20:
#             self.clean_home()
#         elif self.money < 0:
#             self.work()
#         else:
#             action = random.randint(1, 4)
#
#             if action == 1:
#                 self.gladness += 10
#                 self.home.mess += 5
#                 print("Relaxing")
#             elif action == 2:
#                 self.work()
#                 print("Working")
#             elif action == 3:
#                 self.clean_home()
#                 print("Cleaning")
#             else:
#                 self.shopping("delicacies")
#                 print("Eating treats")
#
#         print("Money:", self.money)
#         print("Gladness:", self.gladness)
#         print("Satiety:", self.satiety)
#
#     def clean_home(self):
#         self.home.mess = 0
#         self.gladness -= 5
#
#
# class Auto:
#     def __init__(self):
#         self.fuel = 100
#         self.strength = 100
#
#     def drive(self):
#         if self.fuel >= 10 and self.strength > 0:
#             self.fuel -= 10
#             self.strength -= 1
#             return True
#         return False
#
#
# class House:
#     def __init__(self):
#         self.food = 50
#         self.mess = 0
#
#
# class Job:
#     def __init__(self):
#         self.salary = 50
#         self.gladness_less = 5
#
#
# nick = Human("Nick")
#
# for day in range(1, 8):
#     nick.live(day)




#
#
# import random
#
# class Human:
#     def __init__(self, name):
#         self.name = name
#         self.money = 100
#         self.food = 50
#         self.gladness = 50
#
#     def live(self, day):
#         print(f"\nDay {day}: {self.name}")
#
#         action = random.randint(1, 4)
#
#         if action == 1:
#             self.food += 10
#             print("Eating")
#         elif action == 2:
#             self.money += 50
#             self.gladness -= 5
#             print("Working")
#         elif action == 3:
#             self.gladness += 10
#             print("Relaxing")
#         else:
#             self.gladness -= 5
#             print("Cleaning")
#
#         print("Money:", self.money)
#         print("Food:", self.food)
#         print("Gladness:", self.gladness)
#
#
# class House:
#     def __init__(self):
#         self.food = 50
#         self.mess = 0
#
#
# class Auto:
#     def __init__(self):
#         self.fuel = 100
#
#
# class Job:
#     def __init__(self):
#         self.salary = 50
#
#
# nick = Human("Nick")
#
# for day in range(1, 8):
#     nick.live(day)