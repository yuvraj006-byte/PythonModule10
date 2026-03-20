from Classes.car import Car 
import random
from tabulate import tabulate

class Race:
    def __init__(self, name, distance, car_list_len):
        self.name = name
        self.distance = distance
        self.car_list = []
        self.hour = 0

        for i in range(car_list_len):
            car = Car(
                registration_number=f"ABC {i + 1}",
                maximum_speed=random.randint(100, 200)
            )
            self.car_list.append(car)

    def hour_passes(self, hour):
        self.hour += hour
        for _ in range(hour):
            for car in self.car_list:
                car.accelerate(random.randint(-10, 15))
                car.drive(1)

    def print_status(self):
        table_data = []
        for car in self.car_list:
            table_data.append([
                car.registration_number,
                car.maximum_speed,
                car.current_speed,
                round(car.travelled_distance, 2)
            ])
        print(tabulate(
            table_data,
            headers=["Registration NO.", "Maximum Speed", "Current Speed", "Travelled Distance"],
            tablefmt="grid"
        ))

    def race_finished(self):
        for car in self.car_list:
            if car.travelled_distance >= self.distance:
                return True
        return False