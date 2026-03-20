from Classes.building import Building

# Create a building with floors 1–10 and 3 elevators
building = Building(1, 10, 3)

# Run elevator 0 to floor 5
building.run_elevator(0, 5)

# Then bring it back to the bottom floor
building.run_elevator(2, 10)