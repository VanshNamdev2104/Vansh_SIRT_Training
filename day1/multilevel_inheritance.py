class grandfather:
    def properties(self):
        print("200 acres of land")
class father(grandfather):
    def car(self):
        print("i have a car")
class son(father):
    def bike(self):
        print("i have a bike")
s=son()
s.properties()
s.car()
s.bike()