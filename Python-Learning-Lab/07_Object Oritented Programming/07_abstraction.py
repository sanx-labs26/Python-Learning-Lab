# Abstractions

from abc import ABC,abstractmethod

class Vechicle(ABC):
    @abstractmethod
    def start(self):
        pass

class Car(Vechicle):
    def start(self):
        print("Car Engine Started")

car = Car()
car.start()