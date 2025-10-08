def fib(n):
    '''
    This is the documentation section of a function. You can see this printed using the __doc__ attribute
    '''
    a, b = 0, 1
    while a < n:
        print(a)
        a, b = b, a + b


fib(10)

print(fib.__doc__)