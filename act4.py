number = int(input("Enter a number: "))
print("Number to be checked:", number)

if number < 15:
    print("Number is smaller than 15")
    if number % 2 == 0:
        print("This is an even number")
    else:
        print("This is an odd number")
else:
    print("Number is greater than or equal to 15")