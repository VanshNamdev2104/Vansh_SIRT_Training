from abc import ABC , abstractmethod
class ATM(ABC):
    def withdraw(self):
        @abstractmethod
        def withdraw(self):
            pass
        @abstractmethod
        def check_balance(self):
            pass
class SBI(ATM):
    def withdraw(self):
        server = "SBI-core banking System"
        language = "JAVA"
        database = "ORACLE"
        print("Cash withdraw successfully")

    def check_balance(self):
        server = "SBI-core banking System"
        language = "JAVA"
        database = "ORACLE"
        print("Checking Balance")

sbi = SBI()
sbi.withdraw()
sbi.check_balance()
    


