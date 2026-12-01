#вариант 6
class Student:
    def __init__(self, name, points):
        self.name = name
        self.points = points

    def add_points(self, amount):
        self.points += amount
        return self.points


a = Student("Анна", 10)
b = Student("Иван", 7)

print(a.name, a.points)
print(b.name, b.points)

print(a.add_points(2))
print(a.points, b.points)