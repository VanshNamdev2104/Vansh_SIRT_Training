class Animal:
    def breathe(self):
        print("breathing")
class Dog(Animal):
    def bark(self):
        print("barking")
class Cat(Animal):
    def meow(self):
        print("meowing")
class pet(Dog,Cat):
    def play(self):
        print("playing")
p=pet()
p.breathe()
p.bark()
p.meow()
p.play()
    
