a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print("The greater number is:", a)
elif b > a:
    print("The greater number is:", b)
else:
    print("Both numbers are equal.")
    if a > 0:
        print("The number is positive.")
    elif a < 0:
        print("The number is negative.")
    else:
        print("The number is zero.")








