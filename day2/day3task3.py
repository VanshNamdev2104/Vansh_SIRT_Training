from abc import ABC, abstractmethod

class engine:
    @abstractmethod
    def start(self):
        pass
    @abstractmethod
    def stop(self):
        pass
class Car(engine):
    def start(self):
        print("car started")
    def stop(self):
        print("car stopped")


c = Car()
c.start()
c.stop()
b = Bike()
b.start()
b.stop()

