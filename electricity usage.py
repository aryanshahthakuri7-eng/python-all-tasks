units=int(input("Enter electricity units used"))
if units<100:
    bill=units*5
elif units <= 300:
    bill=(100*5) + ((units-100)*8)
else:
    bill=(100 * 5) + (200 * 8) + ((units - 300) * 10)
print("Total Electricity Bill: Rs", bill)
    
