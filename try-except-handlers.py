while True:
    try:
        x = int(input("Enter an Integer: "))
        break
    except (ValueError,KeyboardInterrupt):
        print("Input is not an Integer")

        
print(f"Input is an Integer: {x}")