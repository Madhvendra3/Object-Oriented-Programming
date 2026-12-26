from abc import ABC, abstractmethod

class SmartDevice(ABC):

    @abstractmethod
    def operate(self):
        pass


class SmartLight(SmartDevice):
    def operate(self):
        print("Light is ON")


class SmartFan(SmartDevice):
    def operate(self):
        print("Fan is ON")


light = SmartLight()
fan = SmartFan()

devices = [light, fan]

for device in devices:
    device.operate()