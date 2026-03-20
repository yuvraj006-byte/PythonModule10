from Classes.race import Race

race_start = Race("Grand Demolition Derby", 8000, 10)

print(F"========{race_start.name}=========")

race_over = False

while not race_over:
    race_start.hour_passes(1)

    if race_start.hour % 10 == 0:
        print(f"\n--- Status at hour {race_start.hour} ---")
        race_start.print_status()

    if race_start.race_finished():
        race_over = True
        print("======RACE FINISHED======")
        race_start.print_status()