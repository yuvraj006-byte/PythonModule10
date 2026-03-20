from Classes.elevator import Elevator

# Elevator with 20 total floros

elevator = Elevator(1,20)

# Run the elevator and go to floor 6, since 6,5 doesn't exit. :/

elevator.go_to_floor(6.5)

# Finally, print the Final floor number == 6

print(f"Final floor: {elevator.current_floor}")