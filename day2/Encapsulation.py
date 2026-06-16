class Insta:
    __password = "vansh1234"
    __followers = 500

    def change_password(self ,old,new):
        if old == self.__password:
            self.__password = new
            print("password Chnaged")
        else:
            print("Wrong password")

    def add_followers(self):
        self.__followers+=1
        print(f"new follower! Total : {self.__followers}")
    def get_followers(self):
        print(f"Followers : {self.__followers}")

acc = Insta()
acc.change_password("1234","5678")
acc.add_followers()
acc.get_followers()
