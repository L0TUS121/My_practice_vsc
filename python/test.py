class Car:
    model = None
    type = None
    year = None

    def set_data(self, car_model, car_type, car_year):
        self.model = car_model
        self.type = car_type
        self.year = car_year

    def get_data(self):
        print("Model is", self.model, "type:", self.type ,"made in:", self.year)


car1 = Car()
car1.model = "Toyota"
car1.type = "Sedan"
car1.year = 2020

print(car1.model)

car2 = Car()
car2.set_data('Mazda', 'Sedan', '2008')
car2.get_data()

car2.set_data('Mazda', 'Sedan', '2004')
car2.get_data()

#how to use @property

class MyCar:
    def __init__(self, model, type, year):
        self.model = model
        self.type = type
        self._year = year

    @property
    def year(self):
        return self._year

    @year.setter
    def year(self, value):
        if value < 1900 or value > 2023:
            raise ValueError("Year must be between 1900 and 2023")
        self._year = value

car = MyCar("Toyota", "Sedan", 2020)
print(car.year)

try:
    car.year = 2024
except ValueError as e:
    print(e)