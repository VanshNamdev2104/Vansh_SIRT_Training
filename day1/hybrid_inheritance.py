class father:
    def properties(self):
        print("200 acres of land")
class son(father):
    def car(self):
        print("i have a car")
class daughter(father):
    def bike(self):
        print("i have a bike")
class grandson(son,daughter):
    def cycle(self):
        print("i have a cycle")
s=son()
s.properties()
s.car()
d=daughter()
d.properties()
d.bike()
g=grandson()
g.properties()
g.car()
g.bike()
g.cycle()