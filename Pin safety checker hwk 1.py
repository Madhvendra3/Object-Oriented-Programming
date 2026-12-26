class Account:
    def __init__(self, username, pin):
        self.username = username
        self.__pin = pin

    def set_pin(self, new_pin):
        if len(new_pin) == 4 and new_pin.isdigit():
            self.__pin = new_pin
            return True
        return False

    def __str__(self):
        return f"Account: {self.username}, PIN: ****"


a1 = Account("Alex", "1234")

print(a1)

print(a1.set_pin("5678"))

print(a1)