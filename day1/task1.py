class person:
    def walk(self):
        print("walking")
    def talk(self):
        print("talking")
class Student(person):
    def study(self):
        print("studying")
    def attned_class(self):
        print("attneding class")
a = Student()
a.walk()
a.talk()
a.study()
a.attned_class()

