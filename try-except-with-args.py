try:
    x = float(input("Enter an Integer: "))
    if x < 0.0:
        raise ValueError(x)
except ValueError as e:
    print(f"Input {e.args[0]} is an negative floating number ")
else:
    print("There is no exception raised")   
finally:
    print("End of working")

print("Out of the loop")