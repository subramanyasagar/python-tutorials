while True:
    try:
        var1 = input("Enter the first number: ")
        in1 = int(var1)
        var2 = input("Enter the second number: ")
        in2 = int(var2)
        print(in1/in2)
    except ValueError:
        print("Type Error occurred. Please enter valid numbers.")
        continue
    except ZeroDivisionError:
        print("Cannot divide by a Zero")

