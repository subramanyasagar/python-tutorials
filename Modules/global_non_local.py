foo = 10


def outer():
    foo = 20
    print(f"Print outer foo before assignment: {foo}")
    def inner():
        nonlocal foo 
        foo = 30
        print(f"Printing foo value from inner: {foo}")

    inner()
    print(f"Print outer foo value after inner function: {foo} ")


outer()
print(f"Print global foo: {foo}")