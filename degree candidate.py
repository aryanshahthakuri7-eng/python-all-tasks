age = int(input("Enter candidate's age: "))
if age >= 18:
    degree = input("Do you have a degree? (yes/no): ").lower()
    if degree == "yes":
        experience = float(input("Enter years of work experience: "))
        if experience > 3:
            print("Highly Eligible.")
        elif experience >= 1:
            print("Eligible.")
        else:
            print("Under Review.")
    else:
        print("Not eligible (Degree required).")
else:
    print("Not eligible (Age must be 18 or above).")
