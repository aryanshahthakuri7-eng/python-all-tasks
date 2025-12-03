current_floor = 5
pressed_floor = int(input("Enter the floor pressed: "))
if pressed_floor > current_floor:
    print("Lift should go up.")
elif pressed_floor < current_floor:
    print("Lift should go down.")
else:
    print("Lift stays at the current floor.")