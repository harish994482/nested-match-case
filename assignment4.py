
#nested if else
age = int(input("Enter your age: "))

if age >= 18:
    if age >= 18:
        print("You are eligible to vote")
    else:
        print("You are not eligible")
else:
    print("You are too young to vote")


#match case


day = int(input("Enter day number (1-7): "))

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid day")
