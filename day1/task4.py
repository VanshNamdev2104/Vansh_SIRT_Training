class Vehicle:
    def stop(self):
        print("stop")
    def start(self):
        print("start")
class Bus(Vehicle):
    def route(self):
        print("route")
class Bike(Vehicle):
    def Wheelie(self):
        print("wheelie")
class Car(Vehicle):
    def music(self):
        print("music")
b=Bus()
b.route()
b.start()
b.stop()
k=Bike()
k.Wheelie()
k.start()
k.stop()
m=Car()
m.music()
m.start()
m.stop()