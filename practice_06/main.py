#вариант 6
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Общее действие"


class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name)  
        self.color = color      

    def speak(self):
        return "Мяу"


class Dog(Animal):
    def speak(self):
        return "Гав"

first = Cat("Мурка 2", "рыжая")
second = Dog("Бобик 2")

for animal in (first, second):
    print(animal.name, animal.speak())

print(first.color)