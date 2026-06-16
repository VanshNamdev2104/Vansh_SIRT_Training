class MobilePhone:
    __battery = 90

    def charge(self):
        self.__battery += 10
        print(f"Battery: {self.__battery}")
    
    def use_phone(self):
        self.__battery -= 10
        print(f"Battery: {self.__battery}")

    def get_battery(self):
        print("battery is : ", self.__battery)

m = MobilePhone()
m.charge()
m.use_phone()
m.get_battery()


