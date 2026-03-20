from Classes.building import Building

building = Building(1, 10, 3)

# Move some elevators to different floors
building.run_elevator(1, 5)
building.run_elevator(2, 8)
building.run_elevator(3, 3)

# Trigger fire alarm
building.fire_alarm()