from abc import ABC,abstractmethod
class absclass(ABC):
    def print(self,x):
        print ("Value passed to x is: ",x)

    @abstractmethod
    def task(self):
        print("Inside abstract.c.")

class test_class(absclass):
        def task(self):
            print("Inside test.c.")

test_obj = test_class()
test_obj.task()
test_obj.print(100)