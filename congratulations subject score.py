score = float(input("Enter subject score: "))
if score > 90:
    print("Congratulations!")
elif score >= 50 and score <= 90:
    print("You should improve.")
else:
    print("You need to retake the course.")
