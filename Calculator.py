a = float(input("Enter first number : "))
b = float(input("Enter second number : "))

print("Enter an operator 1. Addition 2. Subtraction 3. Multiplication 4. Division")

op = int(input("Enter an operator: "))

match op:
    case 1:
        c = (a + b)
        print (c)

    case 2:
        c = (a - b)
        print (c)

    case 3:
        c = (a * b)
        print (c)

    case 4:
        c = (a / b)
        print (c)       
