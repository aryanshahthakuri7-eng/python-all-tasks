earth_weight = float(input("Enter your weight on Earth: "))
planet = int(input("Enter planet number (1-7): "))
if planet == 1:
    relative_gravity = 0.38       
elif planet == 2:
    relative_gravity = 0.91       
elif planet == 3:
    relative_gravity = 0.38      
elif planet == 4:
    relative_gravity = 2.53       
elif planet == 5:
    relative_gravity = 1.07       
elif planet == 6:
    relative_gravity = 0.89       
elif planet == 7:
    relative_gravity = 1.14      
else:
    print("Invalid planet number")
    exit()
destination_weight = earth_weight * relative_gravity
print("Your weight on the selected planet is:", destination_weight)








