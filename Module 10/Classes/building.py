from .elevator import Elevator

class Building:
    def __init__(self, bottom_floor, top_floor, num_elevators):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.elevators = []

        for _ in range(num_elevators):
            self.elevators.append(Elevator(bottom_floor, top_floor))

    def run_elevator(self, elevator_number, destination_floor):
        if 0 <= elevator_number < len(self.elevators):
            print(f"\nRunning elevator {elevator_number} to floor {destination_floor}")
            self.elevators[elevator_number].go_to_floor(destination_floor)
        else:
            print("Invalid elevator number.")

    def fire_alarm(self):
        print("\n====FIRE ALARM ACTIVATED====")
        print("Sending all elevators to the bottom floor...\n")

        for i, elevator in enumerate(self.elevators):
            print(f"Elevator {i} moving to bottom floor ({self.bottom_floor})")
            elevator.go_to_floor(self.bottom_floor)