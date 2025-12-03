P1=input("Player 1, enter your move (rock/paper/scissors): ").lower()
P2=input("Player 2, enter your move (rock/paper/scissors): ").lower()
if P1=="rock":
    if P2=="rock":
        print("It's a tie!")
    else:
        if P2=="paper":
            print("Player 2 wins!")
        else:
            print("Player 1 wins!")
elif P1=="paper":
    if P2=="paper":
        print("It's a tie!")
    else:
        if P2=="scissors":
            print("Player 2 wins!")
        else:
            print("Player 1 wins!")
else:
    if P2=="scissors":
        print("It's a tie!")
    else:
        if P2=="rock":
            print("Player 2 wins!")
        else:
            print("Player 1 wins!")