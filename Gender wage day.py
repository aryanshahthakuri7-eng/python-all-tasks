age = int(input("Enter age: "))
gender = input("Enter gender (M/F): ").upper()
days = int(input("Enter number of working days: "))
if age >= 18 and age < 30:
    if gender == "M":
        wage_per_day = 700
    else:
        wage_per_day = 750
elif age >= 30 and age <= 40:
    if gender == "M":
        wage_per_day = 800
    else:
        wage_per_day = 850
else:
    wage_per_day = 0
    print("Age not eligible for wage calculation.")
if wage_per_day > 0:
    total_wage = wage_per_day * days
    print("Wage per day:", wage_per_day)
    print("Total wage for", days, "days is:", total_wage)
