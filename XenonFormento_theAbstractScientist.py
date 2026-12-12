from abc import ABC, abstractmethod

class Sensor(ABC):
    @abstractmethod
    def get_reading(self):
        pass

class PHSensor(Sensor):
    def get_reading(self):
        print("Reading 7.2 ph    (Neutral)")

class TemperatureSensor(Sensor):
    def get_reading(self):
        print("Reading 24.5 °C ")

my_sensor = Sensor()

