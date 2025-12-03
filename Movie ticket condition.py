# Movie ticket
num=int(input('Enter a number'))
if num<12:
    print('The Ticket is Free')
elif num>=12 and num<=60:
    membership_card=input('Do the person have a member card')
    if membership_card=='yes':
        price=150
    else:
        price=200
        print(price)
else:
    price=100
    print(price)
