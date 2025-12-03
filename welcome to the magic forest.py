print("Welcome to the Magic Forest")
direction = input("Do you want to go 'north' or 'south'? ").lower()
if direction == "south":
    print("Game Over")
else:
    if direction == "north":
        choice = input("Do you want to 'cross the river' or 'follow the path'? ").lower()
        if choice == "cross the river":
            print("Game Over")
        else:
            if choice == "follow the path":
                creature = input("Choose 'fairy', 'ogre', or 'elf': ").lower()
                if creature == "elf":
                    print("You Win!")
                else:
                    print("Game Over")
            else:
                print("Invalid choice")
    else:
        print("Invalid direction")
