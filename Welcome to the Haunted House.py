print("Welcome to the Haunted House")
direction = input("Do you want to go 'upstairs' or 'downstairs'? ").lower()
if direction == "downstairs":
    print("Game Over")
else:
    if direction == "upstairs":
        action = input("Do you want to 'enter the room' or 'stay outside'? ").lower()
        if action == "enter the room":
            print("Game Over")
        else:
            if action == "stay outside":
                creature = input("Choose 'ghost', 'vampire', or 'werewolf': ").lower()
                if creature == "werewolf":
                    print("You Win!")
                else:
                    print("Game Over")
            else:
                print("Invalid choice")
    else:
        print("Invalid direction")
